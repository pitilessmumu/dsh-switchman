# -*- coding: utf-8 -*-
"""看两格抽屉文档的「抽屉：」针行长什么样，好定「翻针」怎么对。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()
for kw in ("弹黑窗", "中文结构", "不能忘"):
    rows = con.execute("SELECT anchor, text FROM segments WHERE sid='ac000005' AND text LIKE ?",
                       ("%" + kw + "%",)).fetchall()
    for a, t in rows[:1]:
        print("=" * 46, a, kw)
        lines = [x for x in t.splitlines() if x.strip()]
        print("\n".join(lines[:3]))
        print("  …")
        针行 = [x for x in lines if x.strip().startswith("-")]
        print("\n".join(针行[:6]))
