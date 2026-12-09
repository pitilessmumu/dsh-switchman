# -*- coding: utf-8 -*-
"""把五条空手的原话段和他当时的说法抓出来，逐字。"""
import io
import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))

from 共用.册 import 路径  # noqa: E402

db = str(路径.库v3())
out = io.open(os.path.join(".dsh-switchman", "run", "_五条原话.out.txt"), "w", encoding="utf-8")
out.write("库：%s\n" % db)
if not os.path.exists(db):
    out.write("库不存在\n")
    out.close()
    raise SystemExit(1)
c = sqlite3.connect(db)
cols = [r[1] for r in c.execute("PRAGMA table_info(segments)")]
out.write("列：%s\n" % cols)
out.write("段数：%s\n\n" % c.execute("select count(*) from segments").fetchone()[0])

锚们 = ["aef2fa70-1948", "933e0d52-009", "122f3a3c-040", "d3a077d1-036", "181ff755-016"]
for a in 锚们:
    out.write("=" * 70 + "\n")
    out.write("锚：%s\n" % a)
    row = c.execute(
        "select anchor, page_key, length(text) from segments where anchor=?", (a,)
    ).fetchone()
    if not row:
        # 试模糊
        row2 = c.execute(
            "select anchor, page_key, length(text) from segments where anchor like ?", ("%" + a[-6:],)
        ).fetchall()
        out.write("整锚没查到；按尾号查到这些：%s\n" % row2[:8])
        a2 = row2[0][0] if row2 else None
        if not a2:
            continue
    else:
        a2 = row[0]
    txt = c.execute("select text from segments where anchor=?", (a2,)).fetchone()[0] or ""
    out.write("页：%s / 字数 %d\n" % (row[1] if row else "?", len(txt)))
    out.write("---- 原文（头 2600 字）----\n")
    out.write(txt[:2600] + "\n")
out.close()
print("写完了：.dsh-switchman\\run\\_五条原话.out.txt")
