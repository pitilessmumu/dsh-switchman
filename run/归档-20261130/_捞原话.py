# -*- coding: utf-8 -*-
"""捞木木本人的原话：2026-11-01 晚上说「闪一下黑窗」那几句。"""
import sys

sys.path[:0] = [r'.dsh-switchman\v3\run', r'.dsh-switchman\v3\run\模块', r'.dsh-switchman\v3']
from 共用.册 import 存储

con = 存储.connect()
行 = con.execute(
    "SELECT anchor, time, text FROM segments "
    "WHERE time >= '2026-11-01 19:50' AND time <= '2026-11-01 23:00' "
    "AND (text LIKE '%窗%' OR text LIKE '%闪%') ORDER BY time").fetchall()
print('这一晚命中 %d 段' % len(行))
for a, t, x in 行:
    文 = x.replace("\n", " ")
    if "木木" in 文[:400] or "窗" in 文:
        print("\n--- %s %s" % (a, t))
        print(文[:300])
con.close()
