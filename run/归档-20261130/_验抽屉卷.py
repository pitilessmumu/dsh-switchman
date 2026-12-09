# -*- coding: utf-8 -*-
"""只跑抽屉卷五题，验「翻针」这把尺子（时间窗版）。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 模块 import 量具  # noqa: E402

案 = {c.get("锚"): c for c in 量具.CASES if c.get("锚")}
for 锚 in 量具.卷们["抽屉"]:
    q = (案.get(锚) or {}).get("q") or ""
    t = time.time()
    r = 量具._一次(q)
    segs = r.get("segs") or []
    分, 话 = 量具._针分(锚, segs, r.get("route"))
    print("%s  %.1f  %s  [route=%s %.0fs]  %s" %
          ("中" if 分 >= 1.0 else "空", 分, q, r.get("route"), time.time() - t, 话), flush=True)
