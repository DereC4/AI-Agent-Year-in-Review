import os, sys, stats, template

out = sys.argv[1] if len(sys.argv) > 1 else "wrapped.html"
data = stats.collect(2026)
with open(out, "w", encoding="utf-8") as f:
    f.write(template.render(data))
print(os.path.abspath(out))
