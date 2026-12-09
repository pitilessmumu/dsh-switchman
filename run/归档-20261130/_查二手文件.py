# -*- coding: utf-8 -*-
"""按木木给的方向：拿「二手文件」去全量捞当时那回（不走抽屉，直接走 _search）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 找相关  # noqa: E402

for q in ("二手文件", "二手文件 接收 超限"):
    r = 找相关._search(q, k=8) or {}
    segs = r.get("segs") or []
    print("== %s | route=%s 段=%d" % (q, r.get("route"), len(segs)))
    for s in segs[:6]:
        print("   %s | %s | %s" % (s.get("anchor"), s.get("time"),
                                   (s.get("text") or "").replace("\n", " ")[:90]))
