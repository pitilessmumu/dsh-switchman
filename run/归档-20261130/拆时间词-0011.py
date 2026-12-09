# coding: utf-8
"""把 route.py 里的时间词那两段拆走（82-159、182-216），换成从册里拿。一次性工具。"""
import io
import sys

P = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\route.py"
行 = io.open(P, encoding="utf-8").read().splitlines()


def 取(i):  # i 是行号（1 起）
    return 行[i - 1]


assert 取(80).startswith("# ----"), 取(80)
assert 取(82) == 'TODAY = ("今天", 0)', 取(82)
assert 取(159) == "    return None, None", 取(159)
assert 取(182).startswith("HOURS = ["), 取(182)
assert 取(216) == "    return None", 取(216)

插入 = [
    "",
    "# 时间词那张表和两把尺搬进册了（2026-11-13）：切句也要它，册不能反过来咬 route。",
    "from run.共用.册.时间词 import (TODAY, NAMES, RE_NDAY, RE_CN_DATE, RE_BARE_DAY, RE_LAST,",
    "                                parse_time, HOURS, RE_CLOCK, CN_HOUR, parse_hours)",
]

新 = 行[:80] + 插入 + 行[159:181] + 行[216:]
# 行[159:181] = 原 160-181 行（parse_time 后到 HOURS 前），保留了 162-180 那块的注释和触发词
io.open(P, "w", encoding="utf-8", newline="\n").write("\n".join(新) + "\n")
print("route.py 行数 %d -> %d" % (len(行), len(新)))
