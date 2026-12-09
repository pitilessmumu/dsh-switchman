# -*- coding: utf-8 -*-
"""① 那题：到底是哪几个噪声词把候选池带偏的（只测 _search，不整卷跑）。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 找相关  # noqa: E402

锚 = "2f86d109-031"
变体 = [
    ("原句", "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗"),
    ("去口癖", "任务清单 deepseek 蓝色 点开 是不是同一个"),
    ("只留任务清单+蓝色", "任务清单 蓝色"),
    ("只留任务清单+deepseek", "任务清单 deepseek"),
    ("任务清单（对照）", "任务清单"),
]
for 名, 句 in 变体:
    t = time.time()
    r = 找相关._search(句, k=35) or {}
    segs = r.get("segs") or []
    位 = next((i for i, s in enumerate(segs, 1) if s.get("anchor") == 锚), None)
    top = segs[0] if segs else {}
    print("%-18s 段=%2d 锚位=%-4s top=%.3f %s  %.0fs" %
          (名, len(segs), 位, float(top.get("rerank") or 0),
           (top.get("text") or "").replace("\n", " ")[:30], time.time() - t), flush=True)
