# -*- coding: utf-8 -*-
"""柜里每格几根针（格是「格们」，一根针可以挂多格，得摊平数）。"""
import json
import os
import sys
import collections

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉  # noqa: E402

d = 抽屉.读(抽屉.柜路径())
数 = collections.Counter()
for z in (d.get("针") or []):
    格们 = z.get("格")
    if isinstance(格们, list) and 格们 and isinstance(格们[0], list):
        for g in 格们:
            数[tuple(g)] += 1
    elif isinstance(格们, list) and 格们:
        数[tuple(格们)] += 1
print("针总数", len(d.get("针") or []), " 摊平后坐标数", sum(数.values()))
print("2.6 中文结构 针数：", 数.get((2, 6), 0))
print("1.1 球（挂件） 针数：", 数.get((1, 1), 0))
空 = ["%s.%s %s" % (g.get("x"), g.get("y"), g.get("名"))
      for g in (d.get("格") or []) if 数.get((g.get("x"), g.get("y")), 0) == 0]
print("零针的格 %d 个：%s" % (len(空), "、".join(空[:12])))
