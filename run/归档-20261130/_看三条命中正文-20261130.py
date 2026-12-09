import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 找相关, 语义, 候选池

for 名, q in (("任务清单", "任务清单跟 deepseek 上面那个蓝色任务清单 是一个东西吗"),
              ("四层", "翻旧账的检索 分几层 门槛多少"),
              ("中文结构", "聊过中文结构 不止一次 还记得吗")):
    r = 找相关.search(q, k=3)
    print("\n==", 名, "route:", r.get("route"))
    for s in (r.get("segs") or [])[:2]:
        print("  ", s.get("anchor"), "｜", (s.get("text") or "")[:100].replace("\n", " "))
    if not (r.get("segs") or []):
        try:
            语 = 语义.search(q, k=3, floor=0.3) or {}
            for s in (语.get("segs") or [])[:3]:
                print("   [语义]", s.get("anchor"), round(float(s.get("score") or 0), 3),
                      "｜", (s.get("text") or "")[:80].replace("\n", " "))
            print("   语义err:", 语.get("err"))
        except Exception as e:
            print("   语义炸:", type(e).__name__, e)
