# -*- coding: utf-8 -*-
"""情景模拟：同一件事，原句进去 vs 转述后进去。"""
import os, sys, time
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 找相关

原句 = "二下二下，你知道我们为什么没有11月份之前的对话吗？"
转述 = "原文保底是从什么时候开始留的 十月底之前的会话为什么没进记忆库 记忆库最早的记录是哪一天 早期对话没留原文的原因"
for 名, q in (("原句", 原句), ("转述", 转述)):
    t0 = time.time()
    r = 找相关.search(q, k=5)
    segs = r.get("segs") or []
    print("=" * 74)
    print("[%s] %s  (%.1fs)" % (名, q[:36], time.time() - t0))
    print("  route=%s 段数=%d note=%s" % (r.get("route"), len(segs), (r.get("note") or "")[:90]))
    for s in segs[:3]:
        print("   %s｜%s｜%s" % (s.get("anchor"), (s.get("time") or "")[:16],
                                 (s.get("text") or "").replace("\n", " ")[:110]))
