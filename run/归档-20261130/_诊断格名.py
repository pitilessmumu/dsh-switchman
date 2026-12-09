# coding: utf-8
"""诊断：分拣尺里「判出的格名」和「真值格名」为什么一个都对不上。

不出意外是两套名字不同源——判出的是 DB 里 sid=ac000005 那些格的 # 标题，
真值是从柜（抽屉.py 的格文件）里取的格名。两边差一个字，交集就永远空。
只读，不调模型。
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 共用.册 import 抽屉, 定位  # noqa: E402

cs = 定位.cells() or []
print("DB 里的格（定位.cells）：%d 个" % len(cs))
for c in cs[:6]:
    print("   %-14s %s" % (c["anchor"], c["head"]))

柜 = 抽屉.读()
格们 = 柜.get("格") or []
print("\n柜里的格（抽屉.读）：%d 个" % len(格们))
for g in 格们[:6]:
    print("   %d.%d  %s" % (g["x"], g["y"], g.get("名")))

a = set(c["head"].strip() for c in cs)
b = set(str(g.get("名") or "").strip() for g in 格们)
print("\n两边都有的 %d 个" % len(a & b))
print("只在 DB 里（前 8）：%s" % "、".join(sorted(a - b)[:8]))
print("只在柜里（前 8）：%s" % "、".join(sorted(b - a)[:8]))
