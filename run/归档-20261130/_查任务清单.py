# -*- coding: utf-8 -*-
"""① 任务清单那题：原话页里到底怎么说的，有没有「任务清单」这几个字。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 存储  # noqa: E402

db = 存储.connect()
for ref in ("2f86d109-031", "2f86d109-046"):
    row = db.execute("SELECT anchor, sid, n, time, text FROM segments WHERE anchor=?", (ref,)).fetchone()
    if not row:
        print(ref, "查不到", flush=True)
        continue
    print("=" * 50, flush=True)
    print(ref, row[1], "n=%s" % row[2], row[3], flush=True)
    t = (row[4] or "").replace("\r", "")
    print(t[:1600], flush=True)

print("\n--- 库中带「任务清单」的段（前 12 条 anchor / time / 头 40 字）---", flush=True)
rows = db.execute("SELECT anchor, time, substr(text,1,60) FROM segments "
                  "WHERE text LIKE '%任务清单%' ORDER BY time LIMIT 12").fetchall()
for a, tm, x in rows:
    print(a, tm, (x or "").replace("\n", " ")[:60], flush=True)
print("合计", len(rows), flush=True)

print("\n--- 库中带「蓝色」的段 ---", flush=True)
rows = db.execute("SELECT anchor, time, substr(text,1,50) FROM segments "
                  "WHERE text LIKE '%蓝色%' ORDER BY time LIMIT 8").fetchall()
for a, tm, x in rows:
    print(a, tm, (x or "").replace("\n", " ")[:50], flush=True)
