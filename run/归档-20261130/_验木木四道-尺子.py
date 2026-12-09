# 木木那三道带锚的题：只跑尺子，看三把尺子各给几分（答案原样喂一次）
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 模块 import 量具  # noqa: E402

题 = [
    ("①", "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗", "2f86d109-031"),
    ("③", "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
    ("④", "我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046"),
]

锚表 = 量具._锚表()
for 号, q, 锚 in 题:
    t0 = time.time()
    r = 量具._一次(q)
    segs = r.get("segs") or []
    针, 针话 = 量具._针分(锚, segs, r.get("route"))
    段, 段话 = 量具._段分(锚, 锚表, segs)
    轴, 轴话 = 量具._轴分(锚, 锚表, r)
    好 = max(针, 段, 轴)
    print("%s route=%s 段数=%d %.0fs  取最大 %.1f" % (号, r.get("route"), len(segs), time.time() - t0, 好))
    print("   抽屉 %.1f  %s" % (针, 针话))
    print("   全量 %.1f  %s" % (段, 段话))
    print("   时间轴 %.1f  %s" % (轴, 轴话))
