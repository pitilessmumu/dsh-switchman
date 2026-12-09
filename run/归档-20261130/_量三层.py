# -*- coding: utf-8 -*-
"""单题逐层量耗时：看三层各花多久、卡在哪。"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
from 模块 import 量具
from 共用.册 import 咀嚼, 定位, 时间片, 找相关

Q = sys.argv[1] if len(sys.argv) > 1 else "为什么进程活着但钩子收不到事件"

t = time.time(); 嚼果 = 咀嚼.嚼(Q); print("嚼 %.1fs" % (time.time() - t), flush=True)
t = time.time(); r1 = 定位.route(Q, 嚼过=嚼果); print("认格 %.1fs cells=%s skipped=%s" % (time.time() - t, r1.get("cells"), r1.get("skipped")), flush=True)
t = time.time(); r2 = 时间片.piece(Q, 嚼过=嚼果); print("时间片 %.1fs -> %s" % (time.time() - t, (r2 or {}).get("route") if isinstance(r2, dict) else r2), flush=True)
t = time.time(); r3 = 找相关.search(Q, k=8); print("找相关 %.1fs route=%s 段%d" % (time.time() - t, r3.get("route"), len(r3.get("segs") or [])), flush=True)
