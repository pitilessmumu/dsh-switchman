# -*- coding: utf-8 -*-
"""抽屉那把尺子的数据面：五根抽屉卷锚，针账里到底有没有、挂在哪格。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 模块.量具 import _锚表, _柜格针  # noqa: E402

锚表 = _锚表()
格名, 针们 = _柜格针()
print("格数 %d，针账 %d 条" % (len(格名), len(针们)))
for 锚 in ("aef2fa70-5677", "933e0d52-004", "d3a077d1-003", "181ff755-035", "899837dd-019",
           "aef2fa70-2642", "2f86d109-031", "2f86d109-046"):
    页 = 锚表.get(锚) or ""
    天 = 页[:10]
    段 = (页.split("|") + ["", ""])[2] if "|" in 页 else ""
    中 = [(格名.get(c), 针段) for c, 针天, 针段 in 针们
         if 针天 == 天 and 段 and 针段[:5] == 段[:5]]
    print("\n%s  %s" % (锚, 页))
    print("   同天同段起点、针账里挂在：", 中[:4] if 中 else "无")
