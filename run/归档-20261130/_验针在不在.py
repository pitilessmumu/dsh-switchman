import sys, os, json
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉
柜 = 抽屉.读()
针 = 柜.get("针") or []
新 = [p for p in 针 if str(p.get("天"))=="2026-11-05" and p.get("段")=="16:34-17:27"]
print("11-05 16:34 的针：")
for p in 新: print("  ", json.dumps(p, ensure_ascii=False))
print("\n11-01 的针里含 [5,x] 的：")
for p in 针:
    if str(p.get("天"))=="2026-11-01":
        print("  ", json.dumps(p, ensure_ascii=False)[:160])
print("\n格名表（含融合/挂件）：")
for g in 柜.get("格") or []:
    if any(k in (g.get("名") or "") for k in ("融合","挂件","桌面宠物","桌宠","中文结构")):
        print("  ", g.get("x"), g.get("y"), g.get("名"), "|", g.get("说法"))
        try:
            print("     路径:", 抽屉.路径(柜, g.get("x"), g.get("y"), "2026-11-01"))
        except Exception as e:
            print("     路径异常:", type(e).__name__, e)
