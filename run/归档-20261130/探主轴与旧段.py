# coding: utf-8
"""探一探 C 线两条尾巴的现状（只读，不写任何东西）。

一、13 天（2026-11-01 ~ 2026-11-13）的主轴：按「现在轴正本」重算该长什么样，
    跟盘上那份比，报 同 / 不同 / 没文件。
二、记忆\\_旧段 下每个目录：段名在今天那天的轴正本里能不能找到同名的段行。

口径照 册\\页.切一天 的原话：
    轴文本 = 轴原文.replace("\\r\\n","\\n").rstrip("\\n") + "\\n\\n" + "下面 N 个文件夹各是一段，先看这张再决定翻哪段。\\n"
"""
import io
import os
import re
import sys

场地 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V3 = os.path.join(场地, "v3")
sys.path.insert(0, os.path.join(V3, "run"))

from 共用.册 import 轴 as 轴册            # noqa: E402
from 共用.册 import 路径 as 路径册        # noqa: E402

记忆 = str(路径册.记忆())
旧段 = os.path.join(记忆, "_旧段")

天们 = ["2026-11-%02d" % i for i in range(1, 14)]
段名_re = re.compile(r"^(\d{2}\.\d{2})-(\d{2}\.\d{2})")


def 主轴应长(天):
    果 = 轴册.读轴(天)
    原 = 果["原文"].replace("\r\n", "\n").rstrip("\n")
    尾 = "下面 %d 个文件夹各是一段，先看这张再决定翻哪段。\n" % len(果["段"])
    名们 = sorted(x["段"] for x in 果["段"])
    return 原 + "\n\n" + 尾, 名们, len(果["段"])


def 主轴路(天):
    return os.path.join(记忆, 天, "%s-时间主轴.md" % 天)


print("== 一、主轴现状 ==")
主轴账 = []
for 天 in 天们:
    路 = 主轴路(天)
    try:
        新, 名们, 段数 = 主轴应长(天)
    except FileNotFoundError as e:
        print("%s  轴正本不在：%s" % (天, e))
        主轴账.append((天, "无轴", 0))
        continue
    旧 = None
    if os.path.isfile(路):
        try:
            旧 = io.open(路, encoding="utf-8").read()
        except Exception:
            旧 = None
    if 旧 is None:
        态 = "没文件"
    elif 旧 == 新:
        态 = "同"
    else:
        态 = "不同"
    print("%s  段 %2d  %s  盘上 %s 字 / 应 %s 字"
          % (天, 段数, 态, len(旧) if 旧 is not None else "-", len(新)))
    主轴账.append((天, 态, 段数))

print("")
print("== 二、_旧段 能不能切出来 ==")
轴段 = {}
for 天 in 天们:
    try:
        _, 名们, _ = 主轴应长(天)
        轴段[天] = set(名们)
    except FileNotFoundError:
        轴段[天] = set()

行们 = []
if os.path.isdir(旧段):
    for 天 in sorted(os.listdir(旧段)):
        天路 = os.path.join(旧段, 天)
        if not os.path.isdir(天路):
            continue
        for 段 in sorted(os.listdir(天路)):
            段路 = os.path.join(天路, 段)
            if not os.path.isdir(段路):
                continue
            m = 段名_re.match(段)
            名 = "%s-%s" % (m.group(1), m.group(2)) if m else ""
            有轴 = (天 in 轴段) if 天 in 轴段 else False
            能 = bool(名) and 名 in 轴段.get(天, set())
            新页 = os.path.isdir(os.path.join(记忆, 天, 段))
            行们.append((天, 段, 名, 能, 有轴, 新页))

for 天, 段, 名, 能, 有轴, 新页 in 行们:
    print("%s | %-24s | %-12s | 能切=%s | 该天有轴=%s | 新页夹=%s"
          % (天, 段, 名 or "?", "是" if 能 else "否", "是" if 有轴 else "否",
             "是" if 新页 else "否"))

能数 = sum(1 for x in 行们 if x[3])
print("")
print("合计 _旧段 %d 个：能切 %d 个、切不出 %d 个" % (len(行们), 能数, len(行们) - 能数))
print("主轴：不同 %d 天、没文件 %d 天"
      % (sum(1 for x in 主轴账 if x[1] == "不同"), sum(1 for x in 主轴账 if x[1] == "没文件")))
