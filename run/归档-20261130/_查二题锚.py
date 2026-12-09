# -*- coding: utf-8 -*-
"""11-03 12:39-13:10 与 11-06 17:45-18:10 的段，找“全量代码交给智谱”那回的痕迹。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()
for lo, hi in [("2026-11-03 12:39", "2026-11-03 13:10"), ("2026-11-06 17:45", "2026-11-06 18:10")]:
    rows = con.execute(
        "SELECT anchor, time, text FROM segments WHERE time >= ? AND time <= ? ORDER BY time", (lo, hi)
    ).fetchall()
    print("\n### %s ~ %s" % (lo, hi))
    for a, t, text in rows:
        s = " ".join((text or "").split())
        if any(k in s for k in ["智谱", "超", "全量", "分流", "慢", "等"]):
            print(" ", a, "|", t, "|", s[:150])
