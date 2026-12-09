# -*- coding: utf-8 -*-
"""看判格的原始回话：模型到底报了几号，是不是被我那句「第 12 格」和 1..12 的过滤吃掉。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 定位, 外呼  # noqa: E402

原始 = []
真chat = 外呼.chat


def 记(prompt, timeout=60, temperature=0.2, 告警=None):
    out = 真chat(prompt, timeout=timeout, temperature=temperature, 告警=告警)
    原始.append((len(prompt), out))
    return out


外呼.chat = 记

题们 = [
    ("①任务清单蓝色", "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗"),
    ("③中文结构", "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"),
]
for 名, q in 题们:
    原始.clear()
    picks = 定位.judge([q])
    print("\n==== %s  picks=%s" % (名, picks), flush=True)
    for 长, txt in 原始:
        print("  prompt %d 字，回话：" % 长, flush=True)
        print(txt, flush=True)
print("\n格表字数：", len(定位._grid_text()), flush=True)
print("格表头 300 字：", 定位._grid_text()[:300], flush=True)
