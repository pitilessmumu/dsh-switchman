"""第 12 条第一批：把「一次性·零引用」的散件挪进 run\\归档-20261130\\（不删，只挪）。

依据 .dsh-switchman\\work\\散件清点-20261130.tsv 的「档」列。只动 目录=run 且 档=一次性·零引用。
先跑一遍是干跑；带 --落 才真挪。挪完写一份 manifest（原路 → 新路），随时能挪回去。

用法：
  python .dsh-switchman\\run\\归档散件-20261130.py          # 干跑，只报数
  python .dsh-switchman\\run\\归档散件-20261130.py --落     # 真挪
"""
import io
import os
import shutil
import sys

家 = os.getcwd()
_SW = os.path.join(家, ".dsh-switchman")
表 = os.path.join(_SW, "work", "散件清点-20261130.tsv")
归档 = os.path.join(_SW, "run", "归档-20261130")
落 = "--落" in sys.argv

if not os.path.isfile(表):
    print("没有清点表：%s（先跑 散件清点-20261130.py）" % 表)
    raise SystemExit(2)

条们 = []
with io.open(表, encoding="utf-8") as f:
    头 = f.readline().rstrip("\n").split("\t")
    for 行 in f:
        if not 行.strip():
            continue
        片 = 行.rstrip("\n").split("\t")
        if len(片) < len(头):
            片 += [""] * (len(头) - len(片))
        条 = dict(zip(头, 片))
        if 条.get("目录") == "run" and 条.get("档") == "一次性·零引用":
            条们.append(条)

缺 = [t["文件名"] for t in 条们 if not os.path.isfile(os.path.join(_SW, "run", t["文件名"]))]
if 缺:
    print("表里有、盘上没有（跳过）：%s" % "、".join(缺[:6]))

print("要挪：%d 件 → %s" % (len(条们), 归档))
if not 落:
    for t in 条们[:10]:
        print("  ·", t["文件名"], "｜", t.get("首行", "")[:34])
    print("（干跑，一个字节没动）")
    raise SystemExit(0)

os.makedirs(归档, exist_ok=True)
记 = os.path.join(_SW, "work", "散件归档-20261130.manifest.tsv")
搬了 = 0
with io.open(记, "w", encoding="utf-8", newline="\n") as mf:
    mf.write("原路\t新路\n")
    for t in 条们:
        旧 = os.path.join(_SW, "run", t["文件名"])
        新 = os.path.join(归档, t["文件名"])
        if not os.path.isfile(旧):
            continue
        if os.path.exists(新):
            print("目标已存在，跳过：%s" % 新)
            continue
        shutil.move(旧, 新)
        mf.write("%s\t%s\n" % (旧, 新))
        搬了 += 1
print("挪走 %d 件；manifest：%s" % (搬了, os.path.relpath(记, 家)))
