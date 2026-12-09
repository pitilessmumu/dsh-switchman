# -*- coding: utf-8 -*-
"""复审用：留底 hybrid.py / route.py 与当前件对 diff。只读。"""
import difflib
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前"
现 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3"


def 读(p):
    with open(p, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


for fn in ("hybrid.py", "route.py"):
    a, b = 读(os.path.join(根, fn)), 读(os.path.join(现, fn))
    d = list(difflib.unified_diff(a.splitlines(), b.splitlines(), "留底/" + fn, "现/" + fn,
                                  lineterm="", n=2))
    print("=" * 25, fn, "老", len(a.splitlines()), "行 新", len(b.splitlines()), "行 差异", len(d), "行")
    for x in d:
        print(x)
