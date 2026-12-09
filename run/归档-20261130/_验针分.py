# -*- coding: utf-8 -*-
"""离线验「翻针」这把尺子：拿真格子文档喂它，看判得对不对。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 存储  # noqa: E402
from 模块.量具 import _针分  # noqa: E402

con = 存储.开()
计 = [
    ("933e0d52-004", "弹黑窗", "闪黑窗：针 20:29 落在 20:17-20:40 窗里，该 1.0"),
    ("d3a077d1-003", "不能忘", "四份记忆：该看它的针行"),
    ("aef2fa70-2642", "中文结构", "中文结构：16:34 那页不在格的针行里，该 0"),
    ("aef2fa70-5677", "钩子", "钩子：整叠那事"),
    ("181ff755-035", "换壳", "换壳先叫他"),
]
for 锚, kw, 说 in 计:
    row = con.execute("SELECT anchor, text FROM segments WHERE sid='ac000005' AND text LIKE ?",
                      ("%" + kw + "%",)).fetchone()
    分, 话 = _针分(锚, [{"text": row[1]}] if row else [], "格定位")
    print("%-14s ← %-22s %s  %s" % (锚, (row[0] if row else "没找到"), 分, 话))
    print("     （%s）" % 说)
