# -*- coding: utf-8 -*-
"""历史回填 20261120-1932：只读，列两天每个页头的原话 + 段表行对照（写生产前先看一遍）。"""
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
出 = []
for 天 in ("2026-11-19", "2026-11-20"):
    页根 = os.path.join(根, "记忆", 天)
    for d in sorted(os.listdir(页根)):
        对 = os.path.join(页根, d, d + "-对话.md")
        if not os.path.isfile(对):
            continue
        with open(对, encoding="utf-8") as f:
            头 = f.readline().rstrip("\n")
        出.append({"天": 天, "目录": d, "页头": 头})
with open(os.path.join(根, ".dsh-switchman", "run", "回填-页头.txt"), "w", encoding="utf-8") as f:
    for r in 出:
        f.write("%s %s | %s\n" % (r["天"], r["目录"], r["页头"]))
print("页数", len(出))
