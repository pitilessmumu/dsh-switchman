import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 找相关

试 = {
    "任务清单": "任务清单 硬链接 蓝色 桌面",
    "一格": "时间轴 一条线 装不进任何一格 形状",
    "外审分工": "外审 五千行 全量留给 WB 出题",
}
for 名, q in 试.items():
    r = 找相关.search(q, k=3)
    print("\n==", 名, "｜", q, "｜route:", r.get("route"))
    for s in (r.get("segs") or [])[:3]:
        print("  ", s.get("anchor"), round(float(s.get("rank") or 0), 3),
              "｜", (s.get("text") or "")[:90].replace("\n", " "))
