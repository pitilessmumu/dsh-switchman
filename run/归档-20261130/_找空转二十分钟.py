# -*- coding: utf-8 -*-
"""找 18 分钟以上的空档：候选 11-03 12:00-14:00、11-06 19:30-21:30、11-02 22:00-01:00、11-14 04:00-07:00。"""
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()
wins = [
    ("2026-11-03 12:00", "2026-11-03 14:30"),
    ("2026-11-06 19:30", "2026-11-06 21:30"),
    ("2026-11-02 22:00", "2026-11-03 01:00"),
    ("2026-11-14 04:00", "2026-11-14 07:00"),
]
for lo, hi in wins:
    rows = con.execute(
        "SELECT anchor, time, text FROM segments WHERE time >= ? AND time <= ? ORDER BY time", (lo, hi)
    ).fetchall()
    print("\n### %s ~ %s（%d 段）" % (lo, hi, len(rows)))
    prev = None
    for a, t, text in rows:
        if not t or len(t) < 19:
            continue
        try:
            d = datetime.strptime(t, "%Y-%m-%d %H:%M:%S")
        except Exception:
            continue
        if prev and (d - prev[0]).total_seconds() >= 1080:
            gap = int((d - prev[0]).total_seconds() // 60)
            print("  空档 %d 分：%s -> %s" % (gap, prev[1], t))
            print("    前段 %s | %s" % (prev[2], prev[3][:70]))
            print("    后段 %s | %s" % (a, " ".join(text.split())[:70]))
        prev = (d, t, a, " ".join(text.split()) if text else "")
