# -*- coding: utf-8 -*-
"""把 11-27 20:24–22:03 那一段（就是刚补上 C 号的那段）的对话原文捞出来，找「语料」后面那段解决办法。"""
import glob
import importlib
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
for p in (r".dsh-switchman\v3", r".dsh-switchman\v3\run"):
    if p not in sys.path:
        sys.path.insert(0, p)
模 = importlib.import_module("模块.切页")
落 = os.path.join(".dsh-switchman", "tmp", "补轴原文", "2026-11-27-C")
os.makedirs(落, exist_ok=True)
try:
    r = 模.切一段("2026-11-27", "3954db17", "2026-11-27 20:24:35", "2026-11-27 22:03:56", 落盘=落)
    print("切出：", [(x.get("类"), x.get("字")) for x in (r.get("页") or [])])
except Exception as e:
    print("切段炸:", type(e).__name__, e)

路 = glob.glob(os.path.join(落, "**", "*对话*.md"), recursive=True)
if not 路:
    print("没有对话页"); sys.exit(0)
s = io.open(路[0], encoding="utf-8").read()
print("对话", len(s), "字")
i, n = 0, 0
while n < 8:
    j = s.find("语料", i)
    if j < 0:
        break
    print("--- …%s…" % s[max(0, j - 300):j + 380].replace("\n", " "))
    n += 1
    i = j + 2
print("命中", n)
