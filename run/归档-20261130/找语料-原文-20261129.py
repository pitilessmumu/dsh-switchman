# -*- coding: utf-8 -*-
"""在那两段对话原文里找「语料」，把上下文抓出来——用户说 28/29 晚上聊过语料的处理办法。"""
import glob
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
根 = os.path.join(".dsh-switchman", "tmp", "补轴原文")
for 天 in ("2026-11-26", "2026-11-28"):
    for p in glob.glob(os.path.join(根, 天, "**", "*对话*.md"), recursive=True):
        s = io.open(p, encoding="utf-8").read()
        print("=====", os.path.basename(p), len(s), "字")
        i, n = 0, 0
        while n < 6:
            j = s.find("语料", i)
            if j < 0:
                break
            print("--- …%s…" % s[max(0, j - 220):j + 260].replace("\n", " "))
            n += 1
            i = j + 2
        if n == 0:
            print("（这一份里没有「语料」）")
