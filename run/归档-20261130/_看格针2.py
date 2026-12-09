import sys, os, json
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉
柜 = 抽屉.读()
针 = 柜.get("针") or []
def 是格(g, x, y):
    for e in (g or []):
        if isinstance(e, (list, tuple)) and len(e) == 2 and e[0] == x and e[1] == y:
            return True
    return False
命 = [p for p in 针 if 是格(p.get("格"), 2, 6)]
print("中文结构(2,6) 针数:", len(命))
for p in 命[:12]:
    print("  ", json.dumps(p, ensure_ascii=False)[:200])
print("\n11-05 那天的针：")
for p in 针:
    if str(p.get("天")) == "2026-11-05":
        print("  ", json.dumps(p, ensure_ascii=False)[:200])
