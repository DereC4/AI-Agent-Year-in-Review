import datetime, glob, json, os, zipfile

HOME = os.path.expanduser("~")

def _ts(v):
    if isinstance(v, (int, float)):
        return datetime.datetime.fromtimestamp(v if v < 1e12 else v / 1000).astimezone()
    if isinstance(v, str) and v:
        return datetime.datetime.fromisoformat(v.replace("Z", "+00:00")).astimezone()
    return None

def scan_claude(year):
    rows = []
    for fp in glob.glob(os.path.join(HOME, ".claude", "projects", "*", "*.jsonl")):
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
                    rows.append(("Claude Code", sid, dt, role, txt))
                except Exception:
                    pass
    return rows

def scan_codex(year):
    rows = []
    for fp in glob.glob(os.path.join(HOME, ".codex", "sessions", "**", "*.jsonl"), recursive=True):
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
                        txt = str(p.get("content", ""))
                        rows.append(("Codex", sid, dt, role, txt))
                except Exception:
                    pass
    return rows

def scan_gemini_cli(year):
    rows = []
    for fp in glob.glob(os.path.join(HOME, ".gemini", "tmp", "*", "chats", "*.json")):
        sid = os.path.basename(fp)
        try:
            data = json.load(open(fp, "r", encoding="utf-8", errors="ignore"))
            for m in data if isinstance(data, list) else data.get("messages", []):
                dt = _ts(m.get("timestamp") or m.get("createTime"))
                if not dt or dt.year != year:
                    continue
                role = "user" if m.get("type") == "user" or m.get("role") == "user" else "assistant"
                rows.append(("Gemini CLI", sid, dt, role, str(m.get("content", ""))))
        except Exception:
            pass
    return rows

def scan_zip(path, year):
    rows = []
    if not path or not os.path.exists(path):
        return rows
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not name.endswith("conversations.json"):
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
                    rows.append((ai, sid, dt, role, txt))
    return rows

def scan_extra(year, zip_paths=()):
    rows = scan_claude(year) + scan_codex(year) + scan_gemini_cli(year)
    for zp in zip_paths:
        rows += scan_zip(zp, year)
    return rows
