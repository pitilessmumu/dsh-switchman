# -*- coding: utf-8 -*-
"""智谱+外审+全量 的落点，以及 11-02/11-14 外审窗口里的长时间空档。"""
import os
import sys
import re
from datetime import datetime

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()

print("### 同时含 智谱 和 (全量|整包|模块交付|交过去|发过去)")
rows = con.execute("SELECT anchor, time, text FROM segments WHERE text LIKE '%智谱%' ORDER BY time").fetchall()
for a, t, text in rows:
    if re.search(r"全量|整包|模块交付|交过去|发过去|超|限制", text):
        i = text.find("智谱")
        print(" ", a, "|", t, "|", re.sub(r"\s+", " ", text[max(0, i - 60):i + 120]))

print("\n### 11-02 22:00 ~ 11-03 01:00 相邻空档 >= 10 分钟")
rows = con.execute(
    "SELECT anchor, time FROM segments WHERE time >= '2026-11-02 22:00' AND time <= '2026-11-03 01:00' ORDER BY time"
).fetchall()
prev = None
for a, t in rows:
    try:
        d = datetime.strptime(t, "%Y-%m-%d %H:%M:%S")
    except Exception:
        continue
    if prev and (d - prev[0]).total_seconds() >= 600:
        print("  空档", prev[1], "->", t, int((d - prev[0]).total_seconds() // 60), "分")
    prev = (d, t)

print("\n### 11-14 03:30 ~ 07:00 相邻空档 >= 10 分钟")
rows = con.execute(
    "SELECT anchor, time FROM segments WHERE time >= '2026-11-14 03:30' AND time <= '2026-11-14 07:00' ORDER BY time"
).fetchall()
prev = None
for a, t in rows:
    try:
        d = datetime.strptime(t, "%Y-%m-%d %H:%M:%S")
    except Exception:
        continue
    if prev and (d - prev[0]).total_seconds() >= 600:
        print("  空档", prev[1], "->", t, int((d - prev[0]).total_seconds() // 60), "分")
    prev = (d, t)
