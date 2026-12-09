# -*- coding: utf-8 -*-
"""补查两题的锚点：桥停摆、智谱 stdout 混进别的东西。"""
import sys, os, sqlite3
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
from 共用.册 import 存储

db = sqlite3.connect(str(存储.库路()))
db.row_factory = sqlite3.Row

def find(label, kws, kinds=("木木", "二夏"), lo="2026-10-30", hi="2026-11-09", n=6):
    print("\n##### %s" % label)
    for kw in kws:
        for kind in kinds:
            rows = db.execute(
                "SELECT anchor, page_key, time, length(text) n, substr(replace(text,char(10),' '),1,80) t "
                "FROM segments WHERE kind=? AND text LIKE ? AND time>=? AND time<? "
                "ORDER BY time ASC LIMIT ?", (kind, "%" + kw + "%", lo, hi, n)).fetchall()
            for r in rows:
                print("  [%s|%s] %s pg=%s %s (%d) %s" % (kw, kind, r["anchor"], r["page_key"],
                                                          r["time"], r["n"], r["t"]))

find("桥停摆", ["20 条", "上限", "桥"])
find("stdout 泄漏", ["答案泄漏", "掺", "混着", "脏"])
db.close()
