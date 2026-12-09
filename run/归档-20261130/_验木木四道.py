# 木木卷三道（带锚）原话一次喂进去：看层级退回、回声两折以后是什么样
import sys, os, io, time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 共用.册 import 找相关

题 = [
    ("①", "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗", "2f86d109-031"),
    ("③", "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
    ("④", "我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046"),
]
out = io.StringIO()
for 号, q, 锚 in 题:
    t0 = time.time()
    r = 找相关.search(q, k=8) or {}
    segs = r.get("segs") or []
    位 = None
    for i, s in enumerate(segs):
        if s.get("anchor") == 锚:
            位 = i + 1
            break
    out.write("\n=== %s route=%s 段=%d 锚在第 %s 位  %.0fs\n"
              % (号, r.get("route"), len(segs), 位 or "没进", time.time() - t0))
    for ev in (r.get("events") or []):
        out.write("   事件：%s\n" % ev)
    for s in segs[:6]:
        out.write("   %-14s rerank=%-7s rank=%-7s %s\n"
                  % (s.get("anchor"), s.get("rerank"), s.get("rank"),
                     (s.get("text") or "")[:52].replace("\n", " ")))
    out.write("   跳过：%s\n" % ("；".join(str(x) for x in (r.get("跳过") or []))[:400]))
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_验木木四道.txt")
open(p, "w", encoding="utf-8").write(out.getvalue())
print("写到", p)
