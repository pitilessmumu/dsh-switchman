# -*- coding: utf-8 -*-
"""把还没重切的日子一次性切好页（只写 .dsh-switchman\\老天-重切，不碰正本、不碰视图）。

用法：python .dsh-switchman\\run\\_切剩余天.py 2026-11-09 2026-11-10 ...
不给日子就把 11-09 到 11-18 里还没有页目录的天全切一遍。
一天一行结论：天 段=N 页目录=M 结果。
"""
import os
import sys

工作区 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(工作区, ".dsh-switchman", "v3", "run"))

from 共用.册 import 段表  # noqa: E402
from 模块 import 切页  # noqa: E402

落盘 = os.path.join(工作区, ".dsh-switchman", "老天-重切")


def 页数(天):
    目录 = os.path.join(落盘, 天)
    if not os.path.isdir(目录):
        return None
    return len([x for x in os.listdir(目录) if os.path.isdir(os.path.join(目录, x))])


def main():
    天们 = sys.argv[1:]
    if not 天们:
        天们 = ["2026-11-%02d" % d for d in range(9, 19)]
    for 天 in 天们:
        段数 = 段表.段数(天)
        已有 = 页数(天)
        if 已有 is not None and 已有 == 段数 and 已有 > 0:
            print("%s 段=%d 页目录=%d 跳过（已齐）" % (天, 段数, 已有))
            continue
        try:
            切页.切一天(天, 落盘=落盘)
        except Exception as e:  # 切不动就报出来，不吞
            print("%s 段=%d 页目录=%s 切页失败：%s: %s" % (天, 段数, 已有, type(e).__name__, e))
            continue
        新 = 页数(天)
        旗 = "齐" if 新 == 段数 else "不齐"
        print("%s 段=%d 页目录=%s %s" % (天, 段数, 新, 旗))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    main()
