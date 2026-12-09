# 证据：几道题现在的头八段长什么样（哪天的、分多少、route 是什么）
# 只看「今晚的段占了几席」，不改任何东西。
import sys, os, io, time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 共用.册 import 找相关, 拆问
from 模块 import 量具

锚表 = 量具._锚表()

问们 = [
    "我再问你一遍，我们到底聊没聊过桌宠、悬浮球和桌面宠物融合，我们写过这方面的代码和方案吗",
    "我们聊过中文结构吗 我记得还聊过不止一次的 你还记得吗",
    "你发现我说话有个固定习惯，开头先喊你、结尾把话交回给你，这个习惯你说要落到代码里，落成了没？",
]

out = io.StringIO()
for q in 问们:
    几 = 拆问.拆(q).get("几问") or []
    out.write("\n=== 题：%s\n" % q)
    out.write("    拆出来：%s\n" % " | ".join(e["问"] for e in 几))
    for e in 几:
        t0 = time.time()
        r = 找相关.search(e["问"], k=8) or {}
        out.write("  -- 子问：%s  [route=%s %.0fs 段=%d]\n"
                  % (e["问"], r.get("route"), time.time() - t0, len(r.get("segs") or [])))
        for s in (r.get("segs") or [])[:8]:
            a = s.get("anchor") or ""
            页 = 锚表.get(a) or ""
            out.write("     %-14s %s  score=%-6s rerank=%-6s  %s\n"
                      % (a, 页[:10],
                         s.get("score"), s.get("rerank"),
                         (s.get("text") or "")[:60].replace("\n", " ")))

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_越新证据.txt")
open(p, "w", encoding="utf-8").write(out.getvalue())
print("写到", p, len(out.getvalue()), "字")
