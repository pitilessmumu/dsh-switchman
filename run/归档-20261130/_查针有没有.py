# -*- coding: utf-8 -*-
"""确认 2.6 中文结构那格在柜里到底有没有针；顺便看柜和 DB 的格子是不是两套。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉, 存储  # noqa: E402

d = 抽屉.读(抽屉.柜路径())
针 = d.get("针") or []
print("格==[2,6] 的针：", len([z for z in 针 if z.get("格") == [2, 6]]))
print("所有格坐标里出现 6 的针：", len([z for z in 针 if "6" in json.dumps(z.get("格"))]))
print("柜的立：", d.get("立"))
print("架：", d.get("架"))
con = 存储.开()
print("DB sid=ac000005 段数：", con.execute(
    "SELECT COUNT(1) FROM segments WHERE sid='ac000005'").fetchone()[0])
print("DB kind 分布：", con.execute(
    "SELECT kind, COUNT(1) FROM segments GROUP BY kind ORDER BY 2 DESC LIMIT 6").fetchall())
