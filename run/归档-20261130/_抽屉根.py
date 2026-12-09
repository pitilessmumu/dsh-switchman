import sys, os, json
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉
for n in ("文件夹根", "路径", "柜路径", "报表路径", "账本路径"):
    f = getattr(抽屉, n, None)
    if not f: continue
    try: print(n, "->", f())
    except Exception as e: print(n, "->", type(e).__name__, e)
柜 = 抽屉.读()
print("架:", list(柜.keys())[:10])
格 = 柜.get("格") or []
print("格数:", len(格))
for g in 格:
    s = json.dumps(g, ensure_ascii=False)
    if "中文结构" in s:
        print("命中格:", s[:600])
