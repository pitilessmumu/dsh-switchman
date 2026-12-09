# -*- coding: utf-8 -*-
import os, sys
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 存储
con = 存储.开()
rows = con.execute(
    "SELECT anchor, time, kind, substr(replace(text, char(10), ' '),1,150) FROM segments "
    "WHERE time >= ? AND time <= ? AND kind IN ('木木','二夏') ORDER BY time",
    ("2026-11-01 22:50:00", "2026-11-01 23:15:00")).fetchall()
print("22:50-23:15 共 %d 段" % len(rows))
for a, t, k, h in rows:
    print("%s %s %s｜%s" % (t[11:19], k, a[-9:], h))
