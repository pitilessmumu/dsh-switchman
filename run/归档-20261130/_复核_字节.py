# -*- coding: utf-8 -*-
"""复审用：把 HEAD 里几份关键文件用字节取出来，跟现文件比内容（绕开 PowerShell 重定向的编码坑）。"""
import hashlib
import os
import subprocess

T = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(os.path.dirname(T), "v3")


def head(p):
    return subprocess.run(["git", "-C", V3, "show", "HEAD:" + p], capture_output=True).stdout


def 同(a, b):
    return a.replace(b"\r\n", b"\n") == b.replace(b"\r\n", b"\n")


for p in ("hybrid.py", "quiz.py", "route.py", "config.py"):
    h = head(p)
    now = open(os.path.join(V3, p), "rb").read()
    print("%-10s HEAD %6d 字节 / 现在 %6d 字节 → %s" % (p, len(h), len(now),
                                                   "同" if 同(h, now) else "不同"))

h = head("词表.txt")
c = open(os.path.join(V3, "run", "共用", "册", "词表.txt"), "rb").read()
print("词表 HEAD vs 册\\词表.txt:", "同" if 同(h, c) else "不同",
      "| 行数 %d vs %d" % (len(h.splitlines()), len(c.splitlines())))
if not 同(h, c):
    hl, cl = h.splitlines(), c.splitlines()
    print("  只 HEAD 有:", [x.decode("utf-8", "replace") for x in hl if x not in cl][:10])
    print("  只 册 有:", [x.decode("utf-8", "replace") for x in cl if x not in hl][:10])
