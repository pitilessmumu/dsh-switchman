# -*- coding: utf-8 -*-
"""考卷拆分用：把三根锚在原文页里出现的时刻和所在轮次打出来。只读。"""
import io
import os
import re
import sys

页 = sys.argv[1] if len(sys.argv) > 1 else r"记忆\2026-11-04\00.22-02.12\00.22-02.12-对话.md"
根 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
页 = os.path.join(根, 页)
锚们 = sys.argv[2:] or ["球消失", "hookd", "侧键", "API 研究计划", "微调"]

RE_时 = re.compile(r"\[(\d{2}:\d{2}:\d{2})\]")
行们 = io.open(页, encoding="utf-8").read().splitlines()
最后 = "?"
计 = {a: 0 for a in 锚们}
for 号, 行 in enumerate(行们, 1):
    时 = RE_时.search(行)
    if 时:
        最后 = 时.group(1)
        continue
    for a in 锚们:
        if a in 行 and 计[a] < 3:
            计[a] += 1
            print("%-10s %s  行%d  %s" % (a, 最后, 号, 行.strip()[:60]))
print("---- 两个候选断点附近 ----")
for a in ("00:36", "01:38"):
    前 = [l for l in 行们 if ("[" + a) in l]
    print(a, "出现", len(前), "处")
