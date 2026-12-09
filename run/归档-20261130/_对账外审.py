# -*- coding: utf-8 -*-
"""把外审格和它挂的日期窗口、以及 11-14/11-15 那几段原文对一遍。"""
import os
import sys
import re

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()
cols = [r[1] for r in con.execute("PRAGMA table_info(segments)")]
print("列：", cols)

row = con.execute("SELECT * FROM segments WHERE anchor = ?", ("ac000005-039",)).fetchone()
print("\n=== 外审格 ac000005-039 ===")
print(row[cols.index("text")].strip())
print("\n=== 其它字段 ===")
for c in cols:
    if c != "text":
        print(c, "=", row[cols.index(c)])

# 11-14 / 11-15 全段扫关键词
kw = ["超限", "线程", "空转", "分流", "体量", "接收", "API", "外审", "复审"]
print("\n=== 11-14 / 11-15 命中 ===")
daycol = "day" if "day" in cols else None
q = "SELECT anchor, text FROM segments WHERE anchor LIKE 'aef2fa70-%'"
hits = 0
for anchor, text in con.execute(q):
    t = text or ""
    m = re.search(r"2026-11-(14|15)|11-(14|15)", t[:400])
    if not m:
        continue
    found = [k for k in kw if k in t]
    if found:
        hits += 1
        head = re.sub(r"\s+", " ", t.strip())[:110]
        print(anchor, "|", ",".join(found), "|", head)
print("命中段数：", hits)
