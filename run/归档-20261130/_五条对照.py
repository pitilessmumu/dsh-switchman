# -*- coding: utf-8 -*-
"""五条空手：题面（我起的问法）＋ 同一页里他说的原话（逐字）。"""
import io
import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))

from 共用.册 import 路径  # noqa: E402
from 模块 import 量具  # noqa: E402

锚们 = ["aef2fa70-1948", "933e0d52-009", "122f3a3c-040", "d3a077d1-036", "181ff755-016"]
案 = {c.get("锚"): c for c in 量具.CASES if c.get("锚")}

db = str(路径.库v3())
c = sqlite3.connect(db)
out = io.open(os.path.join(".dsh-switchman", "run", "_五条对照.out.txt"), "w", encoding="utf-8")

for a in 锚们:
    q = 案.get(a)
    out.write("=" * 72 + "\n锚：%s\n" % a)
    out.write("题面（我起的）：%s\n" % (q.get("q") if q else "CASES 里没找到"))
    page = c.execute("select page_key from segments where anchor=?", (a,)).fetchone()[0]
    out.write("页：%s\n" % page)
    rows = c.execute(
        "select n, kind, substr(text,1,400) from segments where page_key=? order by n", (page,)
    ).fetchall()
    out.write("这一页共 %d 段：\n" % len(rows))
    for n, kind, t in rows:
        t = (t or "").replace("\n", " / ")
        out.write("  [%s n=%s] %s\n" % (kind, n, t))
    out.write("\n")
out.close()
print("写完：_五条对照.out.txt")
