# -*- coding: utf-8 -*-
"""2.6 的 6 根针是哪几天；④ 那格（球和挂件融合）在柜里叫什么、针在哪。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉  # noqa: E402

d = 抽屉.读(抽屉.柜路径())
针 = d.get("针") or []


def 含(z, x, y):
    格们 = z.get("格") or []
    if 格们 and isinstance(格们[0], list):
        return [x, y] in 格们
    return 格们 == [x, y]


print("--- 2.6 中文结构的针 ---")
for z in 针:
    if 含(z, 2, 6):
        print("  天=%s 段=%s 起点=%s 轮=%s sid=%s" % (z.get("天"), z.get("段"), z.get("起点"),
                                                   z.get("轮"), z.get("sid")))
print("\n--- 格名里带「融合 / 挂件 / 桌宠」的 ---")
for g in (d.get("格") or []):
    if any(k in (g.get("名") or "") for k in ("融合", "挂件", "桌宠", "球")):
        print("  %s.%s %s" % (g.get("x"), g.get("y"), g.get("名")))
print("\n--- 针里指向 2026-11-05 那天的 ---")
for z in 针:
    if (z.get("天") or "").startswith("2026-11-05"):
        print("  天=%s 段=%s 格=%s" % (z.get("天"), z.get("段"), json.dumps(z.get("格"))))
