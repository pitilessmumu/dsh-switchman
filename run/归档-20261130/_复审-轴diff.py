# -*- coding: utf-8 -*-
"""复审用：留底 axis.py 与 新 axis.py / 册\轴窗.py 对 diff。只读。"""
import difflib

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前"
老 = open(根 + r"\axis.py", encoding="utf-8").read().replace("\r\n", "\n")
新 = open(r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\axis.py", encoding="utf-8").read().replace("\r\n", "\n")
窗 = open(r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册\轴窗.py", encoding="utf-8").read().replace("\r\n", "\n")


def diff(a, b, na, nb):
    d = list(difflib.unified_diff(a.splitlines(), b.splitlines(), na, nb, lineterm="", n=1))
    print("=" * 20, na, "vs", nb, "差异行", len(d))
    for x in d:
        print(x)


print("老 axis.py 行数", len(老.splitlines()), "新", len(新.splitlines()))
diff(老, 新, "留底axis", "新axis")
# 老 axis 里那几段：从 "LANE_ENV" 到 "def tag(" 之前
i = 老.index("LANE_ENV")
j = 老.index("def tag(")
老块 = 老[i:j]
k = 窗.index("LANE_ENV")
新块 = 窗[k:]
diff(老块, 新块, "留底axis轴窗块", "册轴窗")
