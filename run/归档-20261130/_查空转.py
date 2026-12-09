# -*- coding: utf-8 -*-
"""二手文件（sid=ac…）里到底怎么记的那件事：搜「空转」「体量」「超限」。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()
for kw in ("空转", "体量", "超限", "分流"):
    rows = con.execute(
        "SELECT anchor, sid, substr(text,1,120) FROM segments WHERE text LIKE ? LIMIT 6",
        ("%" + kw + "%",)).fetchall()
    print("== %s：%d 段" % (kw, len(rows)))
    for a, sid, x in rows:
        print("   %s %s %s" % (a, sid, (x or "").replace("\n", " ")[:96]))
