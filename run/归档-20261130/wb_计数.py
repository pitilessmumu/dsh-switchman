# coding: utf-8
"""外审临时量具：数每个门调了几次 嚼/分析；顺带查注册表交叠（只读，不写任何东西）。"""
import contextlib
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(os.path.dirname(HERE), "v3", "run")
sys.path.insert(0, RUN)

import importlib.util  # noqa: E402

import 共用  # noqa: E402

_规格 = importlib.util.spec_from_file_location("mainmod", os.path.join(RUN, "main", "main.py"))
main = importlib.util.module_from_spec(_规格)
_规格.loader.exec_module(main)

真调 = 共用.调
次数 = {}


def 量具(名, *参数, **关键字):
    次数[名] = 次数.get(名, 0) + 1
    if 名 in ("时间片", "认格", "认节", "找相关"):
        # 门后面的重活拿掉，只量「主程序到门之前嚼了几次」
        return {"note": "stub", "time": "", "segs": [], "cells": ["格A"],
                "book": "", "sects": []}
    return 真调(名, *参数, **关键字)


共用.调 = 量具

门 = (
    ("时间片", main.子_时间片, ["11月4号早上6点聊了什么"]),
    ("认格", main.子_认格, ["11月4号早上6点聊了什么"]),
    ("认节", main.子_认节, ["犯错和任务清单"]),
    ("找相关", main.子_找相关, ["11月4号早上6点聊了什么"]),
    ("嚼", main.子_嚼, ["11月4号早上6点聊了什么"]),
)
for 名, 函数, 参数 in 门:
    次数.clear()
    出 = io.StringIO()
    结果 = ""
    try:
        with contextlib.redirect_stdout(出):
            结果 = 函数(参数)
        错 = ""
    except Exception as e:  # 量具不因为门里报错停下
        错 = "%s: %s" % (type(e).__name__, e)
    print("%-4s 嚼=%d 分析=%d 错=%s" % (名, 次数.get("嚼", 0), 次数.get("分析", 0), 错 or "无"))
    if 名 in ("认格", "找相关"):
        话 = (str(结果 or "") + 出.getvalue()).strip()
        print("     输出：%s" % 话.replace("\n", " / "))

表 = 共用.清单()
能 = set(表["能调"])
没 = set(表["还没搬"])
print("注册：能调 %d / 还没搬 %d / 交叠 %s" % (len(能), len(没), sorted(能 & 没) or "无"))
空白 = sorted(k for k, v in 表["能调"].items() if not (v["说"] or "").strip())
print("说明为空：%s" % ("、".join(空白) or "无"))
坏 = []
for k in sorted(能):
    try:
        共用.取(k)
    except Exception as e:
        坏.append("%s(%s)" % (k, type(e).__name__))
print("取不到：%s" % ("、".join(坏) or "无"))
