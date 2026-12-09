# coding: utf-8
"""对比同一天：正本轴 与 记忆里那份旧主轴，各列出段行（只列段头）。
用法：python _重切-轴对照.py [天 ...]
"""
import io
import os
import re
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
正本根 = os.path.join(根, ".dsh-switchman", "axis", "正本", "轴")
记忆根 = os.path.join(根, "记忆")
行 = re.compile(r"^\s*-\s*([A-Z])\s+(\d{1,2}[:.]\d{2}(?::\d{2})?)\s*[-–]\s*(\d{1,2}[:.]\d{2}(?::\d{2})?)\s*(?:\[([0-9a-f]{8})\])?")


def 取(路):
    out = []
    if not os.path.isfile(路):
        return out
    for x in io.open(路, encoding="utf-8").read().splitlines():
        m = 行.match(x)
        if m:
            out.append("%s %s-%s %s" % (m.group(1), m.group(2), m.group(3), m.group(4) or ""))
    return out


for 天 in (sys.argv[1:] or ["2026-11-%02d" % i for i in range(1, 14)]):
    a = 取(os.path.join(正本根, 天 + ".md"))
    b = 取(os.path.join(记忆根, 天, 天 + "-时间主轴.md"))
    print("== %s 正本=%d 旧主轴=%d" % (天, len(a), len(b)))
    print("  正本：" + " | ".join(a))
    print("  旧轴：" + " | ".join(b))
