import argparse, os, stats, template

p = argparse.ArgumentParser()
p.add_argument("-o", "--out", default="wrapped.html")
p.add_argument("-y", "--year", type=int, default=2026)
p.add_argument("-z", "--zip", action="append", default=[])
a = p.parse_args()
data = stats.collect(a.year, a.zip)
with open(a.out, "w", encoding="utf-8") as f:
    f.write(template.render(data))
print(os.path.abspath(a.out))
