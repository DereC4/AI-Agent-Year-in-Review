import collections, datetime, getpass, glob, json, os, re, sqlite3, subprocess, urllib.request, adapters

BRAIN = os.path.join(os.path.expanduser("~"), ".gemini", "antigravity", "brain")
CLI_BRAIN = os.path.join(os.path.expanduser("~"), ".gemini", "antigravity-cli", "brain")
IDE_BRAIN = os.path.join(os.path.expanduser("~"), ".gemini", "antigravity-ide", "brain")
STOP = set("the a an to and or of in is it for on with you my me i this that be are was do if we as at by from your can not have just so but all what how about out up when get one like make use want need would could should https http com www".split())
SWEARS = re.compile(r"\b(fuck|shit|damn|hell|wtf|crap|broken|stupid|useless|ugh|annoying|bruh)\b", re.I)
NOS = re.compile(r"\b(no|nope|stop|wtf|wrong|ugh|bruh)\b", re.I)
SLANG = re.compile(r"\b(lgtm|ship it|bro|just|still broken|same error|try again|continue)\b", re.I)
TOOL_FOLD = {"exec_command": "run_command", "run_terminal_cmd": "run_command", "bash": "run_command", "read": "read_file", "edit": "edit_file", "write": "write_file"}
PRICES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prices.json")
try:
    PRICES = json.load(open(PRICES_FILE, "r", encoding="utf-8")).get("models", {})
except Exception:
    PRICES = {"gemini": [1.5, 7.5, 0.075], "claude": [2.0, 10.0, 0.1], "opus": [4.0, 20.0, 0.2]}
DOMAINS = {"Minecraft": ("minecraft", "fabric", "spigot", "paper", "mod", "gradle", "nbt", "coreprotect"), "Systems & CLI": ("python", "powershell", "bash", "ssh", "plink", "git", "script", "docker"), "Web & UI": ("html", "css", "react", "next", "node", "browser", "svg", "canvas"), "Server Ops": ("server", "pelican", "restic", "backup", "sqlite", "log", "port")}
CODENAMES = ["Corvo Attano", "Emily Kaldwin", "Daud", "Billie Lurk", "Samuel Beechworth"]

_REMOTE_CACHE = None

def _fetch_price(ml):
    global _REMOTE_CACHE
    if _REMOTE_CACHE is None:
        try:
            url = "https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json"
            _REMOTE_CACHE = json.loads(urllib.request.urlopen(url, timeout=8).read())
        except Exception:
            _REMOTE_CACHE = {}
    hit = next((_REMOTE_CACHE.get(p + ml) for p in ("", "gemini/", "vertex_ai/", "anthropic.", "openai/") if isinstance(_REMOTE_CACHE.get(p + ml), dict)), None)
    if hit and hit.get("input_cost_per_token"):
        rate = [round(hit["input_cost_per_token"] * 1e6, 4), round((hit.get("output_cost_per_token") or 0) * 1e6, 4), round((hit.get("cache_read_input_token_cost") or 0) * 1e6, 4)]
        PRICES[ml] = rate
        try:
            doc = json.load(open(PRICES_FILE, "r", encoding="utf-8")) if os.path.exists(PRICES_FILE) else {"models": {}}
            doc["models"][ml] = rate
            doc["as_of"] = datetime.date.today().isoformat()
            json.dump(doc, open(PRICES_FILE, "w", encoding="utf-8"), indent=2)
        except Exception:
            pass
        return rate
    return None

def _rate(m):
    ml = re.sub(r"(-tiered)?-(low|medium|high)$", "", (m or "gemini").lower())
    if ml in PRICES:
        return PRICES[ml]
    found = _fetch_price(ml)
    if found:
        return found
    return next((v for k, v in PRICES.items() if k in ml), [2.0, 10.0, 0.1])

def _human_model(m):
    if not m or m == "Antigravity":
        return "Antigravity"
    parts = m.split("-")
    tiers = {"low": "(Low)", "medium": "(Medium)", "high": "(High)"}
    out = [tiers.get(p, p.capitalize()) for p in parts if p != "tiered"]
    return " ".join(out)

def _user_name():
    try:
        n = subprocess.check_output(["git", "config", "user.name"], text=True, stderr=subprocess.DEVNULL).strip()
        if n:
            return n.split()[0]
    except Exception:
        pass
    return getpass.getuser()

def _varint_ts(meta):
    if not meta or meta[0] != 0x0A or len(meta) < 4 or meta[2] != 0x08:
        return None
    i, ts, sh = 3, 0, 0
    while i < len(meta):
        b = meta[i]; i += 1
        ts |= (b & 0x7F) << sh
        if not (b & 0x80):
            break
        sh += 7
    try:
        return datetime.datetime.fromtimestamp(ts).astimezone() if 1.6e9 < ts < 2e9 else None
    except Exception:
        return None

def _proj(path):
    parts = [p for p in re.split(r"[/\\]+", path.strip("\"'")) if p and ":" not in p]
    for marker in ("GitHub", "github", "scratch", "repos", "Projects", "dev", "src", "Desktop", "Documents"):
        if marker in parts:
            i = parts.index(marker)
            if i + 1 < len(parts):
                return parts[i + 1]
    return parts[-2] if len(parts) >= 2 else ""

def collect(year=2026, zip_paths=(), anon=False):
    dirs = [d for b in (BRAIN, CLI_BRAIN, IDE_BRAIN) for d in glob.glob(os.path.join(b, "*")) if os.path.isdir(d) and os.path.basename(d) != "tempmediaStorage"]
    y_dirs = [d for d in dirs if datetime.datetime.fromtimestamp(os.path.getmtime(d)).year == year]
    mtimes = [datetime.datetime.fromtimestamp(os.path.getmtime(d)) for d in y_dirs]
    months = collections.Counter(dt.strftime("%b") for dt in mtimes)
    month_order = [datetime.date(year, m, 1).strftime("%b") for m in range(1, 13) if datetime.date(year, m, 1).strftime("%b") in months]
    artifacts = sum(1 for d in y_dirs for f in glob.glob(os.path.join(d, "*.md")))
    files = [f for b in (BRAIN, CLI_BRAIN, IDE_BRAIN) for f in glob.glob(os.path.join(b, "*", ".system_generated", "logs", "transcript.jsonl"))]
    prompts, responses, errors, subagents, media_cnt, swear_cnt, no_cnt, slang_cnt, lines_written, mcp_calls = 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
    in_c, out_c, think_c, active_mins, api_cost = 0, 0, 0, 0.0, 0.0
    tok_in, tok_out, tok_cache = 0, 0, 0
    tools, days, day_toks, words, phrases, exts, cmds, deleg, projs, skills, models, swears_by_day = (collections.Counter() for _ in range(12))
    hours, weekdays = [0] * 24, [0] * 7
    longest, first_ever = (0, "Deep work session"), None
    ai_prompts, ai_sessions = collections.Counter({"Antigravity": 0}), {"Antigravity": set(os.path.basename(d) for d in y_dirs)}
    day_ais = collections.defaultdict(set)
    jsonl_sids = {os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(f)))) for f in files}
    scanned_dbs = set()
    for b in (BRAIN, CLI_BRAIN, IDE_BRAIN):
        cdir = os.path.join(os.path.dirname(b), "conversations")
        for cf in glob.glob(os.path.join(cdir, "*.pb")) + glob.glob(os.path.join(cdir, "*.db")):
            dt = datetime.datetime.fromtimestamp(os.path.getmtime(cf))
            sid = os.path.splitext(os.path.basename(cf))[0]
            if dt.year != year:
                continue
            if sid not in ai_sessions["Antigravity"]:
                ai_sessions["Antigravity"].add(sid)
                mtimes.append(dt)
                months[dt.strftime("%b")] += 1
            if cf.endswith(".db") and sid not in jsonl_sids and sid not in scanned_dbs:
                scanned_dbs.add(sid)
                try:
                    con = sqlite3.connect(f"file:{cf}?mode=ro", uri=True)
                    rows_db = con.execute("SELECT step_type, metadata FROM steps ORDER BY idx").fetchall()
                    con.close()
                    db_steps = len(rows_db)
                    for stype, meta in rows_db:
                        sdt = _varint_ts(meta)
                        if not sdt or sdt.year != year:
                            continue
                        hours[sdt.hour] += 1
                        weekdays[sdt.weekday()] += 1
                        dk = sdt.strftime("%Y-%m-%d")
                        days[dk] += 1
                        day_ais[dk].add("Antigravity")
                        if stype == 14:
                            prompts += 1
                            ai_prompts["Antigravity"] += 1
                    if db_steps > longest[0]:
                        longest = (db_steps, f"Session {sid[:8]} ({dt.strftime('%b %d')})")
                except Exception:
                    pass
    for fp in files:
        steps, first_p, prev_dt = 0, "", None
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if not line.strip():
                    continue
                s = json.loads(line)
                steps += 1
                t, txt = s.get("type"), s.get("content") or ""
                if s.get("status") == "ERROR":
                    errors += 1
                if s.get("media"):
                    media_cnt += len(s.get("media"))
                dt = None
                if ca := s.get("created_at"):
                    try:
                        dt = datetime.datetime.fromisoformat(ca.replace("Z", "+00:00")).astimezone()
                        if dt.year != year:
                            continue
                        hours[dt.hour] += 1
                        weekdays[dt.weekday()] += 1
                        dkey = dt.strftime("%Y-%m-%d")
                        days[dkey] += 1
                        day_ais[dkey].add("Antigravity")
                        if prev_dt:
                            gap = (dt - prev_dt).total_seconds() / 60
                            if 0 < gap <= 15:
                                active_mins += gap
                        prev_dt = dt
                    except Exception:
                        pass
                if t == "USER_INPUT":
                    prompts += 1
                    ai_prompts["Antigravity"] += 1
                    m = re.search(r"<USER_REQUEST>(.*?)</USER_REQUEST>", txt, re.S)
                    clean = (m.group(1) if m else re.sub(r"<[^>]+>", " ", txt)).strip()
                    in_c += len(clean)
                    sw = len(SWEARS.findall(clean))
                    no_cnt += len(NOS.findall(clean))
                    slang_cnt += len(SLANG.findall(clean))
                    if sw:
                        swear_cnt += sw
                        if dt:
                            swears_by_day[dt.strftime("%Y-%m-%d")] += sw
                    for sc in re.findall(r"(?:^|\s)(/[a-z][a-z0-9_-]{2,})", clean):
                        skills[sc] += 1
                    if clean:
                        snip = re.sub(r"\s+", " ", clean)[:72]
                        if not first_p:
                            first_p = snip
                        if dt and (first_ever is None or dt < first_ever[0]):
                            first_ever = (dt, snip)
                    for w in re.findall(r"[a-z]{3,}", clean.lower()):
                        if w not in STOP:
                            words[w] += 1
                elif t == "PLANNER_RESPONSE":
                    responses += 1
                    out_c += len(txt)
                    think_c += len(s.get("thinking") or "")
                    si, so, sc = s.get("input_tokens") or 0, s.get("output_tokens") or 0, s.get("cache_read_tokens") or 0
                    tok_in += si
                    tok_out += so
                    tok_cache += sc
                    ir, orr, cr = _rate(s.get("model"))
                    api_cost += (si * ir + so * orr + sc * cr) / 1_000_000
                    if dt:
                        day_toks[dt.strftime("%Y-%m-%d")] += (s.get("input_tokens") or 0) + (s.get("output_tokens") or 0)
                    models[_human_model(s.get("model") or "Antigravity")] += 1
                    low = txt.lower()
                    for p in ("done", "fixed", "got it", "let's", "absolutely"):
                        if p in low:
                            phrases[p] += 1
                for tc in s.get("tool_calls") or []:
                    raw_n = tc.get("name") or "unknown"
                    n = TOOL_FOLD.get(raw_n, raw_n)
                    tools[n] += 1
                    if n.startswith("mcp_"):
                        mcp_calls += 1
                    if n == "invoke_subagent":
                        subagents += 1
                    if n in ("invoke_subagent", "schedule", "manage_task", "swarm", "run_workflow"):
                        deleg[n] += 1
                    args = tc.get("arguments") or tc.get("args") or {}
                    if isinstance(args, str):
                        try:
                            args = json.loads(args)
                        except Exception:
                            args = {}
                    if n in ("edit_file", "write_file", "read_file"):
                        if n in ("edit_file", "write_file"):
                            lines_written += len((args.get("Content") or args.get("Replacement") or "").splitlines())
                        p = (args.get("Path") or args.get("path") or "").strip("\"'")
                        if "skills" in p.lower() and p.lower().endswith("skill.md"):
                            parts = re.split(r"[/\\]+", p)
                            if len(parts) >= 2:
                                skills["skill:" + parts[-2]] += 1
                        if "." in os.path.basename(p):
                            exts["." + os.path.basename(p).rsplit(".", 1)[-1].lower()] += 1
                        pr = _proj(p)
                        if pr and pr not in (".gemini", "brain", "antigravity"):
                            projs[pr] += 1
                    elif n == "run_command":
                        c = (args.get("CommandLine") or "").strip("\"' ").split()
                        if c and re.match(r"^[a-zA-Z0-9._-]+$", c[0]):
                            cmds[c[0].lower()] += 1
        if steps > longest[0]:
            longest = (steps, first_p or "Deep work session")
    for ai, sid, dt, role, txt, mdl in adapters.scan_extra(year, zip_paths):
        ai_sessions.setdefault(ai, set()).add(sid)
        dkey = dt.strftime("%Y-%m-%d")
        hours[dt.hour] += 1
        weekdays[dt.weekday()] += 1
        days[dkey] += 1
        day_ais[dkey].add(ai)
        if role == "user":
            prompts += 1
            ai_prompts[ai] += 1
            in_c += len(txt)
            sw = len(SWEARS.findall(txt))
            if sw:
                swear_cnt += sw
                swears_by_day[dkey] += sw
            for w in re.findall(r"[a-z]{3,}", txt.lower()):
                if w not in STOP:
                    words[w] += 1
        else:
            responses += 1
            out_c += len(txt)
            ir, orr, _ = _rate(mdl)
            api_cost += ((len(txt) / 4) * orr) / 1_000_000
            if mdl:
                models[_human_model(mdl)] += 1
    sorted_d = sorted(datetime.date.fromisoformat(d) for d in days)
    streak, cur = (1, 1) if sorted_d else (0, 0)
    for i in range(1, len(sorted_d)):
        cur = cur + 1 if (sorted_d[i] - sorted_d[i - 1]).days == 1 else 1
        streak = max(streak, cur)
    total_h = sum(hours) or 1
    total_tok = (tok_in + tok_out) or round((in_c + out_c + think_c) / 4)
    api_cost = round(api_cost or ((in_c / 4) * 1.25 + ((out_c + think_c) / 4) * 5.0) / 1_000_000, 2)
    by_ai = sorted([[ai, len(sids), ai_prompts[ai]] for ai, sids in ai_sessions.items()], key=lambda x: x[1] + x[2], reverse=True)
    tool_calls = sum(tools.values())
    domains = sorted([[d, sum(words[k] for k in ks)] for d, ks in DOMAINS.items()], key=lambda x: x[1], reverse=True)
    top_projs = projs.most_common(5)
    if anon:
        top_projs = [(CODENAMES[i % len(CODENAMES)], v) for i, (_, v) in enumerate(top_projs)]
        first_prompt = (min(mtimes).strftime("%b %d") if mtimes else "N/A", "Despite everything, it's still you.")
        longest = (longest[0], "[redacted]")
    else:
        first_prompt = (first_ever[0].strftime("%b %d"), first_ever[1]) if first_ever else ("N/A", "")
    diary_path = os.path.join(os.path.expanduser("~"), ".antigravity-wrapped-diary.json")
    try:
        diary = json.load(open(diary_path, "r", encoding="utf-8")) if os.path.exists(diary_path) else {}
        diary.update({d: v for d, v in days.items()})
        json.dump(diary, open(diary_path, "w", encoding="utf-8"))
    except Exception:
        pass
    return {
        "year": year,
        "user": _user_name(),
        "anon": anon,
        "total_convos": sum(len(s) for s in ai_sessions.values()),
        "bg_sessions": sum(1 for d in y_dirs if not os.path.exists(os.path.join(d, ".system_generated", "logs", "transcript.jsonl"))),
        "by_ai": by_ai,
        "crossovers": sum(1 for v in day_ais.values() if len(v) > 1),
        "transcript_convos": len(files),
        "artifacts": artifacts,
        "months": [(m, months[m]) for m in month_order],
        "first_date": min(mtimes).strftime("%b %d") if mtimes else "N/A",
        "last_date": max(mtimes).strftime("%b %d") if mtimes else "N/A",
        "first_prompt": first_prompt,
        "prompts": prompts,
        "responses": responses,
        "tool_calls": tool_calls,
        "errors": errors,
        "subagents": subagents,
        "media_cnt": media_cnt,
        "swear_cnt": swear_cnt,
        "no_cnt": no_cnt,
        "slang_cnt": slang_cnt,
        "daily_toks": sorted(day_toks.items()),
        "swears_by_day": sorted(swears_by_day.items()),
        "delegations": deleg.most_common(4),
        "top_tools": tools.most_common(6),
        "top_exts": exts.most_common(6),
        "top_cmds": cmds.most_common(6),
        "top_projs": top_projs,
        "top_skills": skills.most_common(5),
        "top_models": models.most_common(4),
        "domains": domains,
        "in_kb": round(in_c / 1024),
        "out_kb": round(out_c / 1024),
        "think_kb": round(think_c / 1024),
        "tokens_k": round(total_tok / 1000),
        "cache_m": round(tok_cache / 1_000_000, 1),
        "cache_pct": round(100 * tok_cache / max(1, tok_in + tok_cache)),
        "lines_written": lines_written,
        "mcp_calls": mcp_calls,
        "api_cost": api_cost,
        "est_hours": round(active_mins / 60, 1),
        "hours": hours,
        "weekdays": weekdays,
        "peak_hour": hours.index(max(hours)),
        "night_pct": round(100 * sum(hours[:5]) / total_h),
        "active_days": len(days),
        "streak": streak,
        "daily": sorted(days.items()),
        "turns_per_prompt": round(responses / max(1, prompts), 1),
        "err_pct": round(100 * errors / max(1, tool_calls), 1),
        "top_day": days.most_common(1)[0] if days else ("N/A", 0),
        "longest": longest,
        "top_words": words.most_common(8),
        "phrases": phrases.most_common(5),
    }
