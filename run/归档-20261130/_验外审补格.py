# -*- coding: utf-8 -*-
"""验：外审格补进去了没有；重建后检索还通不通。"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 存储  # noqa: E402

con = 存储.开()
row = con.execute("SELECT text FROM segments WHERE anchor = ?", ("ac000005-039",)).fetchone()
t = row[0]
print("外审格有『当时』：", "当时（木木 2026-11-17 04:37 口述" in t)
i = t.find("当时")
print(re.sub(r"\s+", " ", t[i:i + 120]) if i >= 0 else "没找到")
print("段数：", con.execute("SELECT COUNT(*) FROM segments").fetchone()[0])

from 共用.册 import 找相关  # noqa: E402

for q in ["智谱 输出 慢", "外审 全量代码 超限"]:
    r = 找相关.search(q)
    hits = r.get("段") or r.get("命中") or []
    print("\n问：", q, "→", len(hits), "段")
    for h in hits[:4]:
        print("  ", h.get("anchor"), "|", re.sub(r"\s+", " ", (h.get("text") or ""))[:70])
