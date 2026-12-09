import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 派生件, 路径

p = 路径.话题()
print("事表：", p)
d = 派生件._读事表(p)
print("顶层键：", list(d.keys()))
for x in (d.get("件") or []):
    if str(x.get("sid") or "").startswith("c19e910e"):
        print("sid", x["sid"], "标题", x.get("标题"))
        print("区间：", [(y.get("a"), y.get("b")) for y in x.get("事") or []])
        print("末两条：", json.dumps((x.get("事") or [])[-2:], ensure_ascii=False)[:500])
        print("seq 们：", [y.get("seq") for y in x.get("事") or []])
print("读疑：", d.get("问"))
print("疑：", d.get("疑"))
