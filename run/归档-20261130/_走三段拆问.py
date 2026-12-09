# -*- coding: utf-8 -*-
"""四道通用卷走新入口：逐问喂、先到先停。看哪一问到的、到哪一段。"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 模块.量具 import _一次, 通用原话, 通用待定  # noqa: E402

题们 = list(通用原话.items())
for 锚, q in 题们:
    r = _一次(q, 秒=120)
    print("\n=== %s ===" % 锚)
    print("原话：", q)
    for e in r.get("拆问") or []:
        print("  - %s  → route=%s 段=%d" % (e["问"], e["route"], e["段"]))
    print("  命中的问：", r.get("命中的问"))
    for s in (r.get("segs") or [])[:3]:
        print("    ", s.get("anchor"), "|", re.sub(r"\s+", " ", s.get("text") or "")[:70])
