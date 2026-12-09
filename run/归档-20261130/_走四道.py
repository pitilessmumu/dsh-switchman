# -*- coding: utf-8 -*-
"""四道通用卷按「我过完的稿子」逐问进库：不拿原句，只拿拆出来的问法。

每题的稿子分三问：一问实体（那东西是什么）、一问经历（哪天聊过、当时怎么说的）、
一问换说法（当时嘴里真用过的词）。跑完只报落点和原话，不打分。
"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 找相关  # noqa: E402

题们 = [
    ("① 任务清单是不是同一个", "2f86d109-031", [
        ("实体", "任务清单 是不是同一个文件"),
        ("经历", "任务清单 硬链接 断了"),
        ("换说法", "DeepSeek 蓝色能点开的清单"),
    ]),
    ("② 智谱输出慢", "待定", [
        ("实体", "智谱 输出 慢"),
        ("经历", "智谱 混进别的东西 stdout"),
        ("换说法", "智谱 以前发生过 改法"),
    ]),
    ("③ 中文结构不止一次", "aef2fa70-2642", [
        ("实体", "中文结构 什么时候算说完 词边界"),
        ("经历", "中文结构 聊过"),
        ("换说法", "不止一次 中文结构"),
    ]),
    ("④ 悬浮球和桌宠融合", "2f86d109-046", [
        ("实体", "悬浮球 桌面宠物 融合 桌宠"),
        ("经历", "球跟鲸鱼挂件融合"),
        ("换说法", "挂件 融合 方案"),
    ]),
]

for 名, 锚, 拆 in 题们:
    print("\n" + "=" * 56, flush=True)
    print("%s   目标锚 %s" % (名, 锚), flush=True)
    for 类, q in 拆:
        t = time.time()
        try:
            r = 找相关.search(q, k=6) or {}
        except Exception as e:
            print("  %s  %s  → 崩 %s" % (类, q, type(e).__name__), flush=True)
            continue
        segs = r.get("segs") or []
        中 = 锚 in [s.get("anchor") for s in segs]
        print("  [%s] %s  route=%s 段=%d %.0fs%s"
              % (类, q, r.get("route"), len(segs), time.time() - t,
                 "  ★含目标锚" if 中 else ""), flush=True)
        for s in segs[:3]:
            print("      %s | %s | %s" % (s.get("anchor"), s.get("time"),
                                          (s.get("text") or "").replace("\n", " ")[:56]), flush=True)
