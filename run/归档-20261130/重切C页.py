import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 模块 import 切页

r = 切页.切一段("2026-11-30", "3954db17", "07:54:06", "10:40:42", 含止=True, 段号="C")
if isinstance(r, dict):
    for k in ("段", "页", "问题", "字"):
        if k in r:
            print(k, "=", json.dumps(r[k], ensure_ascii=False)[:900])
    print("其余格：", [k for k in r if k not in ("段", "页", "问题", "字")])
else:
    print(repr(r)[:1500])
