# -*- coding: utf-8 -*-
"""把 11-03 的钟索引按「长沉默」切成几簇，给出每簇首末拍（带秒）。"""
import pathlib, re, datetime

W = pathlib.Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
c = W / ".dsh-switchman" / "state" / "clock" / "2026-11-03.txt"
pai = []
for ln in c.read_text(encoding="utf-8", errors="replace").splitlines():
    if not ln or ln.startswith("#") or ln.startswith("["):
        continue
    m = re.match(r"^(\d\d):(\d\d):(\d\d)\s+(木|夏)$", ln.strip())
    if m:
        h, mi, s = map(int, m.groups()[:3])
        pai.append((h * 3600 + mi * 60 + s, m.group(4)))

print("拍数", len(pai))
GAP = 30 * 60
clusters = []
cur = [pai[0]]
for a, b in zip(pai, pai[1:]):
    if b[0] - a[0] > GAP:
        clusters.append(cur)
        cur = [b]
    else:
        cur.append(b)
clusters.append(cur)

def hms(t):
    return f"{t//3600:02d}:{t%3600//60:02d}:{t%60:02d}"

for i, cl in enumerate(clusters):
    s, e = cl[0][0], cl[-1][0]
    print(f"簇{i+1} {hms(s)}-{hms(e)}  {len(cl)}拍  ({len(cl)}条)")
