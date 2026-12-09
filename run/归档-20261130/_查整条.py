# -*- coding: utf-8 -*-
"""抽屉认格以后，整条 找相关.search 给的是什么：route、段锚、针。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 找相关, 抽屉  # noqa: E402

题们 = [
    ("③中文结构", "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
    ("④桌宠融合", "我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046"),
]
for 名, q, 锚 in 题们:
    r = 找相关.search(q, k=8) or {}
    segs = r.get("segs") or []
    print("\n==== %s route=%s 段=%d" % (名, r.get("route"), len(segs)), flush=True)
    for i, s in enumerate(segs[:8], 1):
        print("  %d %s | %s | %.2f | %s" % (i, s.get("anchor"), s.get("time"),
                                            float(s.get("rerank") or 0),
                                            (s.get("text") or "").replace("\n", " ")[:46]), flush=True)
    print("  锚在段里？", 锚 in [s.get("anchor") for s in segs], flush=True)
