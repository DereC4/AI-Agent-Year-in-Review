import collections, datetime, glob, json, os, re, adapters

BRAIN = os.path.join(os.path.expanduser("~"), ".gemini", "antigravity", "brain")
STOP = set("the a an to and or of in is it for on with you my me i this that be are was do if we as at by from your can not have just so but all what how about out up when get one like make use want need would could should https http com www".split())

def collect(year=2026, zip_paths=()):
    dirs = [d for d in glob.glob(os.path.join(BRAIN, "*")) if os.path.isdir(d) and os.path.basename(d) != "tempmediaStorage"]
    y_dirs = [d for d in dirs if datetime.datetime.fromtimestamp(os.path.getmtime(d)).year == year]
    mtimes = [datetime.datetime.fromtimestamp(os.path.getmtime(d)) for d in y_dirs]
    months = collections.Counter(dt.strftime("%b") for dt in mtimes)
    month_order = [datetime.date(year, m, 1).strftime("%b") for m in range(1, 13) if datetime.date(year, m, 1).strftime("%b") in months]
    artifacts = sum(1 for d in y_dirs for f in glob.glob(os.path.join(d, "*.md")))
    files = glob.glob(os.path.join(BRAIN, "*", ".system_generated", "logs", "transcript.jsonl"))
    prompts, responses, errors, tool_calls, subagents = 0, 0, 0, 0, 0
    in_c, out_c, think_c, active_mins = 0, 0, 0, 0.0
    tools, days, words, phrases, exts, cmds, deleg = (collections.Counter() for _ in range(7))
    ai_prompts, ai_sessions = collections.Counter({"Antigravity": 0}), {"Antigravity": set(os.path.basename(d) for d in y_dirs)}
    day_ais = collections.defaultdict(set)
    hours, weekdays = [0] * 24, [0] * 7
    longest, first_ever = (0, "Deep work session"), None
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
                    low = txt.lower()
                    for p in ("done", "fixed", "got it", "let's", "absolutely"):
                        if p in low:
                            phrases[p] += 1
                for tc in s.get("tool_calls") or []:
                    n = tc.get("name") or "unknown"
                    tools[n] += 1
                    tool_calls += 1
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
                        p = (args.get("Path") or args.get("path") or "").strip("\"'")
                        if "." in os.path.basename(p):
                            exts["." + os.path.basename(p).rsplit(".", 1)[-1].lower()] += 1
                    elif n == "run_command":
                        c = (args.get("CommandLine") or "").strip("\"' ").split()
                        if c and re.match(r"^[a-zA-Z0-9._-]+$", c[0]):
                            cmds[c[0].lower()] += 1
        if steps > longest[0]:
            longest = (steps, first_p or "Deep work session")
    for ai, sid, dt, role, txt in adapters.scan_extra(year, zip_paths):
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
            for w in re.findall(r"[a-z]{3,}", txt.lower()):
                if w not in STOP:
                    words[w] += 1
        else:
            responses += 1
            out_c += len(txt)
    sorted_d = sorted(datetime.date.fromisoformat(d) for d in days)
    streak, cur = (1, 1) if sorted_d else (0, 0)
    for i in range(1, len(sorted_d)):
        cur = cur + 1 if (sorted_d[i] - sorted_d[i - 1]).days == 1 else 1
        streak = max(streak, cur)
    total_h = sum(hours) or 1
    api_cost = round(((in_c / 4) * 3 + ((out_c + think_c) / 4) * 15) / 1_000_000, 2)
    by_ai = sorted([[ai, len(sids), ai_prompts[ai]] for ai, sids in ai_sessions.items()], key=lambda x: x[1] + x[2], reverse=True)
    crossovers = sum(1 for v in day_ais.values() if len(v) > 1)
    return {
        "year": year,
        "total_convos": sum(len(s) for s in ai_sessions.values()),
        "by_ai": by_ai,
        "crossovers": crossovers,
        "transcript_convos": len(files),
        "artifacts": artifacts,
        "months": [(m, months[m]) for m in month_order],
        "first_date": min(mtimes).strftime("%b %d") if mtimes else "N/A",
        "last_date": max(mtimes).strftime("%b %d") if mtimes else "N/A",
        "first_prompt": (first_ever[0].strftime("%b %d"), first_ever[1]) if first_ever else ("N/A", ""),
        "prompts": prompts,
        "responses": responses,
        "tool_calls": tool_calls,
        "errors": errors,
        "subagents": subagents,
        "delegations": deleg.most_common(4),
        "top_tools": tools.most_common(6),
        "top_exts": exts.most_common(6),
        "top_cmds": cmds.most_common(6),
        "in_kb": round(in_c / 1024),
        "out_kb": round(out_c / 1024),
        "think_kb": round(think_c / 1024),
        "tokens_k": round((in_c + out_c + think_c) / 4000),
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
