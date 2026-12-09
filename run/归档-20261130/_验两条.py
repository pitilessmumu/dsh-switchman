import sys, os, time
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 找相关
页 = {}
for q, 锚 in [("记忆索引库用什么存的","122f3a3c-040"), ("桥跑一阵就不动了","933e0d52-009")]:
    t=time.time(); r = 找相关.search(q, k=8) or {}
    segs=[s.get("anchor") for s in (r.get("segs") or [])]
    print("%-16s route=%-6s via=%-14s 段=%d 含锚=%s %.0fs" % (q, r.get("route"), str(r.get("via")), len(segs), 锚 in segs, time.time()-t))
