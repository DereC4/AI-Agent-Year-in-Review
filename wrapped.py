import argparse, functools, http.server, json, os, shutil, socket, subprocess, sys, stats, template

p = argparse.ArgumentParser()
p.add_argument("-o", "--out", default="wrapped.html")
p.add_argument("-y", "--year", type=int, default=2026)
p.add_argument("-z", "--zip", action="append", default=[])
p.add_argument("-l", "--lang", default="en", choices=["en", "es", "zh"])
p.add_argument("--anon", action="store_true")
p.add_argument("--json", action="store_true")
p.add_argument("--cli", action="store_true")
p.add_argument("--video", action="store_true")
p.add_argument("--serve", type=int, nargs="?", const=8765)
a = p.parse_args()
data = stats.collect(a.year, a.zip, a.anon)
if a.json:
    print(json.dumps(data, indent=2))
    sys.exit(0)
if a.cli:
    G, C, Y, B, R = "\033[92m", "\033[96m", "\033[93m", "\033[1m", "\033[0m"
    slides = [
        f"{G}{B}AI AGENT YEAR IN REVIEW {data['year']}{R}\n{data['total_convos']} conversations ({data['first_date']} - {data['last_date']}) | {data['streak']}d streak",
        f"{C}{B}BRAINPOWER{R}\n{data['tokens_k']}K tokens (~${data['api_cost']}) | {data['est_hours']}h active",
        f"{Y}{B}TOP TOOLS & PROJECTS{R}\nTools: " + ", ".join(f"{k}({v})" for k, v in data["top_tools"][:4]) + "\nProjects: " + ", ".join(k for k, _ in data["top_projs"][:4]),
        f"{G}{B}CLOCK & RECEIPTS{R}\nPeak: {data['peak_hour']}:00 | Night: {data['night_pct']}% | Longest: {data['longest'][0]} steps",
    ]
    for s in slides:
        print("\n" + s)
    sys.exit(0)
if a.video:
    ff = shutil.which("ffmpeg")
    if not ff:
        print("ffmpeg not found in PATH; skipping video export")
    else:
        subprocess.run([ff, "-y", "-f", "lavfi", "-i", "color=c=#121212:s=1080x1920:d=5", "-vf", f"drawtext=text='AI Agent Year in Review {data['year']} - {data['total_convos']} convos':fontcolor=white:fontsize=48:x=(w-text_w)/2:y=(h-text_h)/2", "wrapped.mp4"], check=False)
with open(a.out, "w", encoding="utf-8") as f:
    f.write(template.render(data, a.lang))
print(os.path.abspath(a.out))
if a.serve:
    ip = socket.gethostbyname(socket.gethostname())
    print(f"http://{ip}:{a.serve}/{os.path.basename(a.out)}")
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=os.path.dirname(os.path.abspath(a.out)))
    http.server.ThreadingHTTPServer(("0.0.0.0", a.serve), h).serve_forever()
