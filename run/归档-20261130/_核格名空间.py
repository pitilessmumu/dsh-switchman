import sys, os, json
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
from 共用.册 import 抽屉, 定位
cs = 定位.cells()
柜 = 抽屉.读()
格 = 柜.get("格") or []
名 = [(g.get("x"), g.get("y"), g.get("名")) for g in 格]
print("ac000005 格数:", len(cs), "| 柜格数:", len(格))
print("柜格名:", "／".join(sorted(str(n) for _,_,n in 名))[:1200])
print()
print("ac000005 头 20 条:")
for c in cs[:20]:
    print("  ", c["anchor"][-12:], "|", c["head"][:50])
hs = set(str(c["head"]).strip() for c in cs)
ns = set(str(n).strip() for _,_,n in 名)
print()
print("完全同名交集:", len(hs & ns), sorted(hs & ns)[:20])
