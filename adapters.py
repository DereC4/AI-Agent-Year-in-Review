import datetime, glob, json, os, sqlite3, zipfile

HOME = os.path.expanduser("~")

def _ts(v):
    if isinstance(v, (int, float)):
        return datetime.datetime.fromtimestamp(v if v < 1e12 else v / 1000).astimezone()
    if isinstance(v, str) and v:
        return datetime.datetime.fromisoformat(v.replace("Z", "+00:00")).astimezone()
    return None

def scan_claude(year):
    rows = []
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(HOME, ".claude")
    for fp in glob.glob(os.path.join(base, "projects", "*", "*.jsonl")):
        sid = os.path.basename(fp)
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    o = json.loads(line)
                    dt = _ts(o.get("timestamp"))
                    if not dt or dt.year != year:
                        continue
                    role = "user" if o.get("type") == "user" else "assistant"
                    msg = o.get("message") or {}
                    c = msg.get("content", "")
                    txt = c if isinstance(c, str) else " ".join(p.get("text", "") for p in c if isinstance(p, dict))
                    rows.append(("Claude Code", sid, dt, role, txt, msg.get("model") or ""))
                except Exception:
                    pass
    return rows

def scan_codex(year):
    rows = []
    base = os.environ.get("CODEX_HOME") or os.path.join(HOME, ".codex")
    for sub in ("sessions", "archived_sessions"):
        for fp in glob.glob(os.path.join(base, sub, "**", "*.jsonl"), recursive=True):
            sid = os.path.basename(fp)
            with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if not line.strip():
                        continue
                    try:
                        o = json.loads(line)
                        dt = _ts(o.get("timestamp"))
                        if not dt or dt.year != year:
                            continue
                        p = o.get("payload") or {}
                        role = p.get("role")
                        if role in ("user", "assistant"):
                            rows.append(("Codex", sid, dt, role, str(p.get("content", "")), p.get("model") or ""))
                    except Exception:
                        pass
    return rows

def scan_gemini_cli(year):
    rows = []
    base = os.path.join(os.environ["GEMINI_CLI_HOME"], ".gemini") if os.environ.get("GEMINI_CLI_HOME") else os.path.join(HOME, ".gemini")
    for fp in glob.glob(os.path.join(base, "tmp", "*", "chats", "*.json*")):
        sid = os.path.basename(fp)
        try:
            raw = open(fp, "r", encoding="utf-8", errors="ignore").read()
            items = [json.loads(l) for l in raw.splitlines() if l.strip()] if fp.endswith(".jsonl") else [json.loads(raw)]
            for data in items:
                msgs = data if isinstance(data, list) else data.get("messages", [data])
                for m in msgs:
                    if not isinstance(m, dict):
                        continue
                    dt = _ts(m.get("timestamp") or m.get("createTime"))
                    if not dt or dt.year != year:
                        continue
                    role = "user" if m.get("type") == "user" or m.get("role") == "user" else "assistant"
                    rows.append(("Gemini CLI", sid, dt, role, str(m.get("content", "")), m.get("model") or ""))
        except Exception:
            pass
    return rows

def scan_generic_json(ai, patterns, year):
    rows = []
    for pat in patterns:
        for fp in glob.glob(pat, recursive=True):
            sid = os.path.basename(fp)
            try:
                raw = open(fp, "r", encoding="utf-8", errors="ignore").read()
                items = [json.loads(l) for l in raw.splitlines() if l.strip()] if fp.endswith(".jsonl") else [json.loads(raw)]
                for o in items:
                    msgs = o if isinstance(o, list) else o.get("messages") or o.get("requests") or [o]
                    for m in msgs:
                        if not isinstance(m, dict):
                            continue
                        dt = _ts(m.get("timestamp") or m.get("createdAt") or m.get("time"))
                        if not dt or dt.year != year:
                            continue
                        r = str(m.get("role") or m.get("type") or "user").lower()
                        role = "user" if "user" in r or "human" in r else "assistant"
                        txt = str(m.get("content") or m.get("text") or m.get("message") or "")
                        rows.append((ai, sid, dt, role, txt, m.get("model") or ""))
            except Exception:
                pass
    return rows

def scan_cursor(year):
    rows = scan_generic_json("Cursor", [os.path.join(HOME, ".cursor", "projects", "*", "agent-transcripts", "**", "*.jsonl")], year)
    dbs = [
        os.path.join(HOME, "AppData", "Roaming", "Cursor", "User", "globalStorage", "state.vscdb"),
        os.path.join(HOME, "Library", "Application Support", "Cursor", "User", "globalStorage", "state.vscdb"),
        os.path.join(HOME, ".config", "Cursor", "User", "globalStorage", "state.vscdb"),
    ]
    for db in dbs:
        if not os.path.exists(db):
            continue
        try:
            con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
            for k, v in con.execute("SELECT key, value FROM ItemTable WHERE key LIKE '%chat%' OR key LIKE '%composer%'"):
                try:
                    data = json.loads(v)
                    for tab in data.get("tabs", []) if isinstance(data, dict) else []:
                        for b in tab.get("bubbles", []):
                            dt = _ts(b.get("createdAt") or b.get("timestamp"))
                            if not dt or dt.year != year:
                                continue
                            role = "user" if b.get("type") == "user" else "assistant"
                            rows.append(("Cursor", tab.get("tabId") or k, dt, role, str(b.get("text") or ""), b.get("modelType") or ""))
                except Exception:
                    pass
            con.close()
        except Exception:
            pass
    for db in glob.glob(os.path.join(HOME, ".cursor", "chats", "*", "*", "store.db")):
        try:
            con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
            for (blob,) in con.execute("SELECT data FROM blobs"):
                try:
                    o = json.loads(blob.decode("utf-8", errors="ignore") if isinstance(blob, bytes) else blob)
                    dt = _ts(o.get("createdAt") or o.get("timestamp"))
                    if dt and dt.year == year:
                        rows.append(("Cursor", os.path.basename(os.path.dirname(db)), dt, "user" if o.get("role") == "user" else "assistant", str(o.get("content") or o.get("text") or ""), ""))
                except Exception:
                    pass
            con.close()
        except Exception:
            pass
    return rows

def scan_opencode(year):
    rows = scan_generic_json("OpenCode", [os.path.join(HOME, ".local", "share", "opencode", "**", "*.json*"), os.path.join(HOME, ".opencode", "**", "*.json*")], year)
    dbs = [os.environ.get("OPENCODE_DB") or "", os.path.join(os.environ.get("LOCALAPPDATA") or "", "opencode", "opencode.db"), os.path.join(HOME, ".local", "share", "opencode", "opencode.db")]
    for db in dbs:
        if not db or not os.path.exists(db):
            continue
        try:
            con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
            for sid, role, data, created in con.execute("SELECT session_id, role, data, time_created FROM message"):
                dt = _ts(created)
                if dt and dt.year == year:
                    rows.append(("OpenCode", sid, dt, "user" if role == "user" else "assistant", str(data or ""), ""))
            con.close()
        except Exception:
            pass
    for db in glob.glob(os.path.join(HOME, ".cursor", "chats", "*", "*", "store.db")):
        try:
            con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
            for (blob,) in con.execute("SELECT data FROM blobs"):
                try:
                    o = json.loads(blob.decode("utf-8", errors="ignore") if isinstance(blob, bytes) else blob)
                    dt = _ts(o.get("createdAt") or o.get("timestamp"))
                    if dt and dt.year == year:
                        rows.append(("Cursor", os.path.basename(os.path.dirname(db)), dt, "user" if o.get("role") == "user" else "assistant", str(o.get("content") or o.get("text") or ""), ""))
                except Exception:
                    pass
            con.close()
        except Exception:
            pass
    return rows

def scan_zip(path, year):
    rows = []
    if not path or not os.path.exists(path):
        return rows
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            bn = os.path.basename(name)
            if not (bn == "conversations.json" or (bn.startswith("conversations-") and bn.endswith(".json"))):
                continue
            data = json.loads(z.read(name).decode("utf-8", errors="ignore"))
            for c in data if isinstance(data, list) else []:
                sid = c.get("id") or c.get("uuid") or "zip"
                is_gpt = "mapping" in c
                ai = "ChatGPT" if is_gpt else "Claude"
                msgs = [n.get("message") for n in c.get("mapping", {}).values() if n.get("message")] if is_gpt else c.get("chat_messages", [])
                for m in msgs:
                    dt = _ts(m.get("create_time") or m.get("created_at"))
                    if not dt or dt.year != year:
                        continue
                    r = (m.get("author") or {}).get("role") if is_gpt else m.get("sender")
                    role = "user" if r in ("user", "human") else "assistant"
                    parts = (m.get("content") or {}).get("parts", []) if is_gpt else [m.get("text", "")]
                    txt = " ".join(str(x) for x in parts if isinstance(x, str))
                    mdl = ((m.get("metadata") or {}).get("model_slug") or "") if is_gpt else ""
                    rows.append((ai, sid, dt, role, txt, mdl))
    return rows

def scan_extra(year, zip_paths=()):
    rows = scan_claude(year) + scan_codex(year) + scan_gemini_cli(year) + scan_cursor(year) + scan_opencode(year)
    rows += scan_generic_json("Droid", [os.path.join(HOME, ".factory", "sessions", "**", "*.jsonl"), os.path.join(HOME, ".droid", "sessions", "**", "*.jsonl")], year)
    rows += scan_generic_json("Copilot", [os.path.join(HOME, ".copilot", "session-state", "*", "events.jsonl"), os.path.join(HOME, ".copilot", "session-state", "*.jsonl")], year)
    rows += scan_generic_json("Hermes", [os.path.join(HOME, ".hermes", "**", "*.json*")], year)
    rows += scan_generic_json("Grok", [os.path.join(HOME, "AppData", "Roaming", "Grok Bot", "**", "*.json*")], year)
    for zp in zip_paths:
        rows += scan_zip(zp, year)
    return rows
