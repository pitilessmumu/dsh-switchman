import sys, os, json, inspect
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉
柜 = 抽屉.读()
针 = 柜.get("针") or []
print("针总数", len(针), "｜样例键", sorted(针[0].keys()) if 针 else None)
from collections import Counter
c = Counter((p.get("x"), p.get("y")) for p in 针)
print("中文结构(2,6) 针数:", c.get((2,6), 0))
for p in 针:
    if (p.get("x"), p.get("y")) == (2,6):
        print("  ", json.dumps(p, ensure_ascii=False)[:220])
print("\n落针签名:", inspect.signature(抽屉.落针))
print("铺签名:", inspect.signature(抽屉.铺))
