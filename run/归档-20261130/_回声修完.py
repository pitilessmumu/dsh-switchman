# 修完验一道：④ 的第一子问还撞不撞今晚的回声段
import sys, os, io, time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 共用.册 import 找相关
from 模块 import 量具

锚表 = 量具._锚表()
问们 = ["写过这方面的代码和方案", "还聊过不止一次"]
out = io.StringIO()
for q in 问们:
    t0 = time.time()
    r = 找相关.search(q, k=8) or {}
    out.write("\n=== %s  [route=%s %.0fs]\n" % (q, r.get("route"), time.time() - t0))
    for ev in (r.get("events") or []):
        out.write("   事件：%s\n" % ev)
    for s in (r.get("segs") or [])[:8]:
        a = s.get("anchor")
        out.write("   %-14s %s rerank=%-6s  %s\n"
                  % (a, (锚表.get(a) or "")[:10], s.get("rerank"),
                     (s.get("text") or "")[:56].replace("\n", " ")))
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_回声修完.txt")
open(p, "w", encoding="utf-8").write(out.getvalue())
print("写到", p)
