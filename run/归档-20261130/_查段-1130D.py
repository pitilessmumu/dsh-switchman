import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 段表

行们 = 段表.表()
当天 = [r for r in 行们 if str(r.get("天")) == "2026-11-30"]
print("当天行数:", len(当天))
if 当天:
    print("列名:", sorted(当天[0].keys()))
for r in 当天:
    print(json.dumps(r, ensure_ascii=False, default=str)[:600])
