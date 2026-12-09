# coding: utf-8
"""动真东西之前先留底：13 天主轴、11-06 轴正本、马上要改的几份代码。

只复制，不改动任何原件。目标目录 E:\\家里备份\\backups\\C线尾巴-20261113-0507\\。
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))

from 共用.册 import 路径 as 路径册            # noqa: E402

场地 = str(路径册.场地())
mem = str(路径册.记忆())
BK = r"E:\家里备份\backups\C线尾巴-20261113-0507"


def 抄(源, 到):
    os.makedirs(os.path.dirname(到), exist_ok=True)
    shutil.copy2(源, 到)
    a, b = os.path.getsize(源), os.path.getsize(到)
    if a != b:
        raise SystemExit("兜底大小对不上：%s %d -> %d" % (源, a, b))
    return a


n = 0
字节 = 0
for i in range(1, 14):
    天 = "2026-11-%02d" % i
    源 = os.path.join(mem, 天, "%s-时间主轴.md" % 天)
    if os.path.isfile(源):
        字节 += 抄(源, os.path.join(BK, "主轴", "%s-时间主轴.md" % 天))
        n += 1
print("主轴兜底 %d 份，%d 字节" % (n, 字节))

源 = os.path.join(场地, "axis", "正本", "轴", "2026-11-06.md")
字节 = 抄(源, os.path.join(BK, "轴正本", "2026-11-06.md"))
print("轴正本兜底：2026-11-06.md，%d 字节" % 字节)

代码们 = [
    os.path.join(场地, "v3", "run", "共用", "册", "页.py"),
    os.path.join(场地, "v3", "run", "共用", "册", "轴.py"),
    os.path.join(场地, "v3", "run", "main", "main.py"),
    os.path.join(场地, "v3", "自查.py"),
    os.path.join(场地, "v3", "留痕.py"),
    os.path.join(场地, "v3", "弯管.py"),
    os.path.join(场地, "v3", "reject.py"),
]
for 源 in 代码们:
    if os.path.isfile(源):
        字节 = 抄(源, os.path.join(BK, "代码", os.path.relpath(源, 场地)))
        print("代码兜底：%s，%d 字节" % (os.path.relpath(源, 场地), 字节))

print("兜底目录：%s" % BK)
