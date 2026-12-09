import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 模块 import 写轴

r = 写轴.抄页起止("2026-11-30", 1795996446000, 1796006437652, "3954db17", 段号="C")
print(json.dumps({k: r.get(k) for k in ("抄了", "码", "理由", "旧起", "旧止", "新起", "新止",
                                        "轴行", "新行", "黄", "抢号", "判") if k in r},
                 ensure_ascii=False, indent=1)[:2500])
