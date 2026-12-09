# -*- coding: utf-8 -*-
"""③④ 为什么整条走成时间轴：看咀嚼.分析给的「归谁」把抽屉挡在门外。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 咀嚼, 定位  # noqa: E402

题们 = [
    ("③中文结构", "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"),
    ("④桌宠融合", "我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗"),
    ("②智普输出慢", "智普的输出怎么这么慢 这个情况是不是以前发生过 我们说过该法"),
]
for 名, q in 题们:
    try:
        定 = 咀嚼.分析(q)
    except Exception as e:
        定 = {"崩": "%s: %s" % (type(e).__name__, e)}
    print("\n%s\n  分析=%s" % (名, 定), flush=True)
    r = 定位.route(q, 定向=定)
    print("  route(带定向): cells=%s track=%s note=%s" % (r.get("cells"), r.get("track"), r.get("note")), flush=True)
