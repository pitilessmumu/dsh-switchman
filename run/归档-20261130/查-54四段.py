import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 派生件, 路径

print("语料目录：", 路径.语料() if hasattr(路径, "语料") else "?")
扫 = 派生件.扫语料()
会 = [s for s in 扫.get("会话") or [] if str(s.get("sid")) .startswith("c19e910e")]
for s in 会:
    print("sid", s["sid"], "段数", len(s["段们"]), "标题", s.get("标题"))
    for x in s["段们"][-6:]:
        print("   ", x.get("时"), (x.get("文") or "").replace("\n", " ")[:70])
print("疑：", (扫.get("问") or [])[:5])
