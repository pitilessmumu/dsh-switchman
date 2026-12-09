# -*- coding: utf-8 -*-
"""咀嚼.分析 拿到「嚼过」时给的归谁，是不是把判格这一门关上了。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 咀嚼  # noqa: E402

题 = [
    ("1", "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗"),
    ("2", "智普的输出怎么这么慢 这个情况是不是以前发生过 我们说过该法"),
    ("3", "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"),
    ("4", "我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗"),
]
for k, q in 题:
    嚼 = 咀嚼.嚼(q)
    定 = 咀嚼.分析(嚼)
    print(k, "嚼.时间=", (嚼 or {}).get("时间"),
          " 分析(嚼过).归谁=", (定 or {}).get("归谁"),
          " 缺=", (定 or {}).get("缺"), flush=True)
