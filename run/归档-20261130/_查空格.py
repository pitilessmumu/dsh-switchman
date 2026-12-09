# -*- coding: utf-8 -*-
"""柜里有多少格是空的：认格认得对、针一根没有，这把尺子就量到 0。"""
import json
import os
import sys
import collections

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉  # noqa: E402

d = 抽屉.读(抽屉.柜路径())
针 = d.get("针") or []
数 = collections.Counter(json.dumps(z.get("格")) for z in 针)
空 = []
for g in (d.get("格") or []):
    k = json.dumps([g.get("x"), g.get("y")])
    if 数.get(k, 0) == 0:
        空.append("%s.%s %s" % (g.get("x"), g.get("y"), g.get("名")))
print("格数 %d，零针的格 %d 个：" % (len(d.get("格") or []), len(空)))
for x in 空:
    print("  ", x)
