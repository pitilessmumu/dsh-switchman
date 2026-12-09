# -*- coding: utf-8 -*-
"""搬的时候是不是一个字一个字抄的：拿 11-12 留底那份 route.py 跟新册逐行比。

只比 piece 函数体和它脚下那 13 个 helper。允许出现的差异只有这几类：
  1. import（根 axis 换成册里的 window / tag / lane_on；run.共用.册.X 换成 from . import X）
  2. DB（sqlite3.connect(DB) 换成 sqlite3.connect(_库路())）
  3. 11-13 之后 route.py 自己又改过的行（如果留底比搬走的那份旧）
其它任何差异都要看一眼。
"""
import difflib
import re
import sys

留底 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前\route.py"
新册 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册\时间片.py"


def 读(p):
    with open(p, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def 段(t, 起, 止=None):
    i = t.index(起)
    j = t.index(止) if 止 else len(t)
    return t[i:j]


老 = 读(留底)
新 = 读(新册)

老helper = 段(老, "def db_span():", "def piece(q, k=5, segs_ok=True):")
新helper = 段(新, "def db_span():", "def piece(q, k=5, segs_ok=True):")
老piece = 段(老, "def piece(q, k=5, segs_ok=True):", "# DECISION: 展开原文要单独报价")
新piece = 段(新, "def piece(q, k=5, segs_ok=True):")

for 名, a, b in (("helper 区", 老helper, 新helper), ("piece", 老piece, 新piece)):
    d = [x for x in difflib.unified_diff(a.splitlines(), b.splitlines(),
                                         "留底/" + 名, "新册/" + 名, lineterm="", n=1)]
    print("=" * 30, 名, "差异", len(d), "行")
    for x in d:
        print(x)
