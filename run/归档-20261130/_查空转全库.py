# -*- coding: utf-8 -*-
"""在整个库里找“空转/超限/线程死/体量/分流”，看二手文件到底记没记。"""
import os
import sys
import re

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()
for kw in ["空转", "超限", "线程死", "代码体量", "分流", "二十分钟"]:
    rows = con.execute(
        "SELECT anchor, sid, kind, time, text FROM segments WHERE text LIKE ? ORDER BY anchor LIMIT 12",
        ("%" + kw + "%",),
    ).fetchall()
    print("\n### %s：%d 段" % (kw, len(rows)))
    for a, sid, kind, t, text in rows:
        i = text.find(kw)
        snip = re.sub(r"\s+", " ", text[max(0, i - 45):i + 55])
        print(" ", a, "|", kind, "|", t, "|", snip)

print("\n### 11-14 04:00-07:00 与 11-15 03:00-04:30 的段（前 90 字）")
rows = con.execute(
    "SELECT anchor, time, text FROM segments WHERE (time >= '2026-11-14 04:00' AND time <= '2026-11-14 07:00') OR (time >= '2026-11-15 03:00' AND time <= '2026-11-15 04:30') ORDER BY time"
).fetchall()
for a, t, text in rows:
    print(" ", a, "|", t, "|", re.sub(r"\s+", " ", text.strip())[:90])
