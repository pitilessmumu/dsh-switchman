import sys, os
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 找相关, 扩问
P = [("zstd","会话原文是压缩的，怎么解开的","aef2fa70-1948"),
     ("桥","桥跑一阵就不动了","933e0d52-009"),
     ("索引库","记忆索引库用什么存的","122f3a3c-040"),
     ("重启","木木说重启的时候我得先问什么","d3a077d1-036"),
     ("轮子","加新功能之前先干什么","181ff755-016")]
print("兜底门槛 EXPAND_FLOOR =", 找相关.EXPAND_FLOOR)
for 名, q, 锚 in P:
    for alt in 扩问.alts(q, limit=2):
        r = 找相关._search(alt, k=8) or {}
        segs = r.get("segs") or []
        top2 = max([float(x.get("rerank") or 0) for x in segs] or [0])
        hit = 锚 in [s.get("anchor") for s in segs]
        print("%-5s alt=%-14s 段=%-2d top2=%.3f %s %s" % (名, alt, len(segs), top2, "过线" if top2>=找相关.EXPAND_FLOOR else "不够线", "含锚" if hit else "不含锚"))
