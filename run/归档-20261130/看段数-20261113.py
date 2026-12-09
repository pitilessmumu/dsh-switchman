# coding: utf-8
"""验收第 1 条：2026-11-05 / 2026-11-07 的 读轴，声明跟解析段数逐项报出来。"""
import os
import sys

根 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(根)
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

import 共用  # noqa: E402

for 天 in ("2026-11-05", "2026-11-07"):
    果 = 共用.轴册.读轴(天)
    声 = 果["声明"][0] if 果["声明"] else None
    段 = 果["段"]
    跨零 = [x["段"] for x in 段 if x["止"].hour < 12 and x["起"].hour >= 22]
    print("%s：声明 %r，解析 %d 段，一致=%s；跨零点段=%s"
          % (天, 声, len(段), 声 == len(段), "、".join(跨零) or "无"))
    print("   首行：%s" % 果["原文"].split("\n")[2][:60])
