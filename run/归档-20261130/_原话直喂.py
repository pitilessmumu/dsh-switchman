# 原话直喂：一个字不改塞进去，看它自己拆到哪、落到哪（木木 06:08 的题）
import sys, os, time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 共用.册 import 找相关
from 模块 import 量具

q = sys.argv[1] if len(sys.argv) > 1 else "我们当时搞轴那个骨架，我们搞了几天来着"
锚表 = 量具._锚表()
t0 = time.time()
r = 找相关.search(q, k=8) or {}
print("问：%s" % q)
print("route=%s  %.0fs  段=%d" % (r.get("route"), time.time() - t0, len(r.get("segs") or [])))
for s in (r.get("segs") or [])[:6]:
    a = s.get("anchor")
    print("  %-14s %s  %s" % (a, (锚表.get(a) or "")[:10],
                              (s.get("text") or "")[:70].replace("\n", " ")))
