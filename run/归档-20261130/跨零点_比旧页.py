# coding: utf-8
"""跨零点三段：旧页 vs 新页，逐类比字数、看真对话在不在。

旧页：记忆\\_旧段\\<天>\\<段>\\<段>-<类>.md
新页：..\\tools\\_跨零点\\<天>\\<段>\\<段>-<类>.md
只比字数与内容特征，不比字节（注入块口径变了）。
"""
import io
import os
import re
import sys

工具 = os.path.dirname(os.path.abspath(__file__))
工作区 = os.path.abspath(os.path.join(工具, "..", ".."))
旧根 = os.path.join(工作区, "记忆", "_旧段")
新根 = os.path.join(工具, "_跨零点")

三 = [("2026-11-05", "23.50-00.31"), ("2026-11-06", "23.20-00.15"), ("2026-11-07", "23.53-00.13")]


def 读(路):
    if not os.path.isfile(路):
        return None
    return io.open(路, encoding="utf-8").read()


def 统计(文):
    """对话/思考页里的实质记号：木木那侧几条、二夏那侧几条、抬头的起止。"""
    d = {}
    d["字"] = len(文)
    d["木木"] = len(re.findall(r"\*\*\[(?:打|说)\] 木木", 文))
    d["二夏"] = len(re.findall(r"\*\*二夏", 文))
    d["思考块"] = len(re.findall(r"\*\*思考 ", 文))
    m = re.search(r"^\s*(\d{4}-\d{2}-\d{2}) (\d{2}:\d{2})[–-](\d{2}:\d{2})", 文, re.M)
    d["抬头"] = ("%s %s–%s" % m.groups()) if m else ""
    return d


for 天, 段 in 三:
    print("=" * 78)
    print("%s %s" % (天, 段))
    for 类 in ("对话", "思考"):
        旧 = 读(os.path.join(旧根, 天, 段, "%s-%s.md" % (段, 类)))
        新 = 读(os.path.join(新根, 天, 段, "%s-%s.md" % (段, 类)))
        if 旧 is None or 新 is None:
            print("  %s：旧在=%s 新在=%s" % (类, 旧 is not None, 新 is not None))
            continue
        a, b = 统计(旧), 统计(新)
        print("  %s 旧 %d 字 / 新 %d 字（比 %.2f）" % (类, a["字"], b["字"], b["字"] / max(a["字"], 1)))
        print("     旧 %s 木木%d 二夏%d | 新 %s 木木%d 二夏%d"
              % (a["抬头"], a["木木"], a["二夏"], b["抬头"], b["木木"], b["二夏"]))
