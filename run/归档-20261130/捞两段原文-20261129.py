# -*- coding: utf-8 -*-
"""把两段没出生的轴的原文捞到临时目录，只读不落记忆（落盘指到 .dsh-switchman\\tmp 下）。"""
import importlib
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
for p in (r".dsh-switchman\v3", r".dsh-switchman\v3\run"):
    if p not in sys.path:
        sys.path.insert(0, p)

模 = importlib.import_module("模块.切页")
根 = os.path.join(".dsh-switchman", "tmp", "补轴原文")
os.makedirs(根, exist_ok=True)

段们 = [
    ("2026-11-26", "2026-11-26 01:05:57", "2026-11-27 20:24:35"),
    ("2026-11-28", "2026-11-27 22:03:56", "2026-11-29 00:47:59"),
]
for 天, 起, 止 in 段们:
    落 = os.path.join(根, 天)
    端 = "一" if 天 == "2026-11-26" else "八"
    try:
        r = 模.切一段(天, "3954db17", 起, 止, 落盘=落, 含止=True)
        print("== %s %s→%s" % (天, 起[11:], 止[11:]))
        for p in (r.get("页") or []):
            print("   ", p.get("类"), p.get("字"), p.get("路") or p.get("目录") or "")
        if r.get("问题"):
            print("   问题:", r["问题"])
    except Exception as e:
        print("== %s 炸: %s: %s" % (天, type(e).__name__, e))
