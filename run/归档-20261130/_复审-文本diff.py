# -*- coding: utf-8 -*-
"""复审用：留底 route.py 的 helper+piece 区 与 册里 时间片.py 逐行 diff（只打印差异）。"""
import difflib

留底 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前\route.py"
新册 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册\时间片.py"


def 读(p):
    with open(p, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


老 = 读(留底)
新 = 读(新册)
i = 老.index("def db_span():")
j = 老.index("# DECISION: 展开原文要单独报价")
老块 = 老[i:j]
k = 新.index("def db_span():")
新块 = 新[k:]
print("留底块 %d 行, 新册块 %d 行" % (len(老块.splitlines()), len(新块.splitlines())))
d = list(difflib.unified_diff(老块.splitlines(), 新块.splitlines(), "留底", "新册", lineterm="", n=1))
print("diff 行数 %d" % len(d))
for x in d:
    print(x)
