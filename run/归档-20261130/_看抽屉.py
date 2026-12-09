import sys, os
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉, 路径
print("柜：", 路径.抽屉())
柜 = 抽屉.读(路径.抽屉()) if hasattr(抽屉, "读") else None
try:
    表 = 抽屉.目录(柜) if 柜 else 抽屉.目录()
    for ln in (表.splitlines() if isinstance(表, str) else 表):
        print(ln)
except Exception as e:
    print("目录读不动：", type(e).__name__, e)
