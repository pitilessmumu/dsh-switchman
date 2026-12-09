# -*- coding: utf-8 -*-
"""从对话页里抽骨架：木木每一轮的原话 + 二夏每一轮的头一段，落成一个小文件，方便看全貌。"""
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
根 = os.path.join(".dsh-switchman", "tmp", "补轴原文")
头 = re.compile(r"^\*\*(木木|二夏)\s*\[([0-9:]+)\]\*\*")
for 天 in ("2026-11-26", "2026-11-28"):
    路 = [x for x in glob.glob(os.path.join(根, 天, "**", "*.md"), recursive=True) if "对话" in x]
    if not 路:
        print(天, "没找到对话页")
        continue
    行们 = io.open(路[0], encoding="utf-8").read().splitlines()
    出 = []
    谁 = None
    桶 = []
    for l in 行们:
        m = 头.match(l)
        if m:
            if 谁:
                文 = "\n".join([x for x in 桶 if x.strip()])
                if 谁 == "木木":
                    出.append("[木] " + 文[:200].replace("\n", " "))
                else:
                    出.append("[夏] " + 文[:160].replace("\n", " "))
            谁, 桶 = m.group(1), []
        elif 谁:
            桶.append(l)
    if 谁:
        文 = "\n".join([x for x in 桶 if x.strip()])
        出.append(("[木] " if 谁 == "木木" else "[夏] ") + 文[:200 if 谁 == "木木" else 160].replace("\n", " "))
    终 = os.path.join(根, "骨架-%s.txt" % 天)
    io.open(终, "w", encoding="utf-8", newline="\n").write("\n".join(出))
    print(天, "轮数", sum(1 for x in 出 if x.startswith("[木]")), "→", 终, len("\n".join(出)), "字")
