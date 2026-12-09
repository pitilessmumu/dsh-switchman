# -*- coding: utf-8 -*-
"""在轴正本/汇总里找「语料」两个字，只打命中处前后一小截，别把整行倒出来。"""
import glob
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
路们 = [os.path.join("记忆", "轴.md")]
路们 += sorted(glob.glob(os.path.join("记忆", "轴", "2026-11-2*.md")))
n = 0
for p in 路们:
    if not os.path.exists(p):
        continue
    for l in io.open(p, encoding="utf-8"):
        i = 0
        while True:
            j = l.find("语料", i)
            if j < 0:
                break
            print("%s … %s" % (os.path.basename(p), l[max(0, j - 90):j + 110].replace("\n", " ")))
            n += 1
            i = j + 2
            if n >= 24:
                break
        if n >= 24:
            break
    if n >= 24:
        break
print("命中", n, "处")
