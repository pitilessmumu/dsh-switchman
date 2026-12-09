# -*- coding: utf-8 -*-
"""复审用：留底 axis.py 的 lane_on/rows/window/tag 与 册\轴窗.py / 轴标.py 对拍（AXIS_LANE=1）。"""
import json
import os
import sys
import types

v3 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3"
if v3 not in sys.path:
    sys.path.insert(0, v3)
os.chdir(v3)
留底 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前\axis.py"

from run.共用.册 import 存储, 轴窗, 轴标  # noqa: E402

sys.modules["db"] = 存储  # 留底 axis 里 rows() 写的是 import db as dbmod；db 已搬进册
src = open(留底, encoding="utf-8").read()
旧 = types.ModuleType("轴_留底")
旧.__file__ = 留底
exec(compile(src, 留底, "exec"), 旧.__dict__)

os.environ["AXIS_LANE"] = "1"
print("lane_on 留底=%s 新=%s" % (旧.lane_on(), 轴窗.lane_on()))
for v in ("0", "1", "on", "true", "yes", " off "):
    os.environ["AXIS_LANE"] = v
    if 旧.lane_on() != 轴窗.lane_on():
        print("!! lane_on 读法在 AXIS_LANE=%r 时不一致" % v)
os.environ["AXIS_LANE"] = "1"

a = 旧.rows(force=True)
b = 轴窗.rows(force=True)
print("rows 行数 留底=%d 新=%d 完全相同=%s" % (len(a), len(b), a == b))
if a != b:
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            print("  第一处不同 第%d行：留底=%r 新=%r" % (i, x, y))
            break
# 键名/键序
print("第一行键序 留底=%s 新=%s 相同=%s" % (list(a[0].keys()), list(b[0].keys()), list(a[0].keys()) == list(b[0].keys())))
days = sorted({r["day"] for r in a})
print("轴行覆盖 %d 天：%s .. %s" % (len(days), days[0], days[-1]))
bad = 0
for d in days:
    for hr in (None, (0, 6), (6, 12), (12, 18), (18, 24)):
        x = 旧.window([d], hr, k=8)
        y = 轴窗.window([d], hr, k=8)
        if x != y:
            bad += 1
            print("!! window 不同：%s %s 留底 %d 行 / 新 %d 行" % (d, hr, len(x), len(y)))
print("window 对拍 %d 天 × 5 档时段，不同 %d 处" % (len(days), bad))
print("window 缺省 k：留底=%d 新=%d" % (len(旧.window(days, None)), len(轴窗.window(days, None))))
print("window 未知日期：留底=%r 新=%r" % (旧.window(["1999-01-01"]), 轴窗.window(["1999-01-01"])))

# tag 对拍：拿几行真实轴行 + 一段正文段
样本 = [dict(r) for r in a[:3]]
样本.append({"anchor": "x", "sid": "2026-11-04", "n": 1, "kind": "轴", "time": "2026-11-04T06:30:00", "text": "06:30 木木：早上好", "axis_lane": True})
样本.append({"anchor": "y", "kind": "正文", "text": "普通段"})
c1 = 旧.tag([dict(s) for s in 样本])
c2 = 轴标.tag([dict(s) for s in 样本])
print("tag 对拍相同=%s" % (c1 == c2))
if c1 != c2:
    for x, y in zip(c1, c2):
        if x != y:
            print("  不同：留底=%r 新=%r" % (x, y))
