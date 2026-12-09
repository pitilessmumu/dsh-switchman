# -*- coding: utf-8 -*-
"""看拆问把四道通用卷拆成什么（只拆不搜，几秒）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 拆问  # noqa: E402

qs = [
    "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗",
    "智普的输出怎么这么慢 这个情况是不是以前发生过 我们说过该法",
    "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗",
    "我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗",
]
for q in qs:
    r = 拆问.拆(q)
    print("\n原话：", q)
    print("  ", r["注"])
    for i, e in enumerate(r["几问"], 1):
        print("   %d) %s" % (i, e["问"]))
        print("      词：", " ".join(e["词"]))
