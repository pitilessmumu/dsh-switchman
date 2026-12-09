import sys, os, time
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 找相关
for q, 锚 in [("桥跑一阵就不动了","933e0d52-009"), ("记忆索引库用什么存的","122f3a3c-040"), ("智谱的输出里混进了别的东西","aef2fa70-1344"), ("为什么进程活着但钩子收不到事件","ac000005-003")]:
    t=time.time(); r = 找相关.search(q, k=8) or {}
    segs=[s.get("anchor") for s in (r.get("segs") or [])]
    print("%-22s route=%-6s via=%-16s 段=%d 含锚=%s %.0fs" % (q[:12], r.get("route"), str(r.get("via"))[:16], len(segs), 锚 in segs, time.time()-t), flush=True)
