# -*- coding: utf-8 -*-
"""① 任务清单那题：锚到底在不在候选池里、排到第几、重排给了多少分。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 找相关  # noqa: E402

q = "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗"
锚 = "2f86d109-031"

for 名, 句 in (("原句", q), ("只留核心", "任务清单 蓝色 点开 是不是同一个")):
    r = 找相关._search(句, k=35) or {}
    segs = r.get("segs") or []
    print("\n==== %s：route=%s 段=%d" % (名, r.get("route"), len(segs)), flush=True)
    for i, s in enumerate(segs[:12], 1):
        print("  %2d %s %s %.3f %s" % (i, s.get("anchor"), s.get("time"),
                                       float(s.get("rerank") or 0),
                                       (s.get("text") or "").replace("\n", " ")[:40]), flush=True)
    有 = [s for s in segs if s.get("anchor") == 锚]
    print("  锚在内？", bool(有), "位置=", next((i for i, s in enumerate(segs, 1) if s.get("anchor") == 锚), None),
          flush=True)
