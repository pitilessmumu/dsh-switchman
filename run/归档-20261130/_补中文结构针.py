import sys, os, json
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉
柜 = 抽屉.读()
try:
    rec = 抽屉.落针(柜, "2026-11-05", "16:34-17:27", [[2, 6]],
                     起点="2026-11-05 16:34", 轮=7, sid="aef2fa70",
                     轴起="2026-11-05 16:34:36", 轴止="2026-11-05 17:27:46")
    print("落针返回:", json.dumps(rec, ensure_ascii=False)[:300] if rec else rec)
except Exception as e:
    print("落针失败:", type(e).__name__, e)
    sys.exit(1)
try:
    抽屉.存(柜)
    print("存：OK")
except Exception as e:
    print("存失败:", type(e).__name__, e); sys.exit(1)
try:
    r = 抽屉.铺(柜)
    print("铺：OK", str(r)[:120])
except Exception as e:
    print("铺失败:", type(e).__name__, e)
