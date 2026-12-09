# -*- coding: utf-8 -*-
"""补了 11-27 那行之后，段表这四天认不认得上——认上了就说明轴那一行真的接住了。"""
import importlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
for p in (r".dsh-switchman\v3", r".dsh-switchman\v3\run"):
    if p not in sys.path:
        sys.path.insert(0, p)
段表 = importlib.import_module("共用.册.段表")
for 天 in ("2026-11-26", "2026-11-27", "2026-11-28", "2026-11-29"):
    try:
        行们 = 段表.日志表(天=天)
        话 = "；".join("%s→%s 号=%r 源=%r" % ((r.get("起字") or "")[11:19], (r.get("止字") or "")[11:19],
                                            r.get("号"), r.get("号源")) for r in 行们)
        print("%s OK %d 段：%s" % (天, len(行们), 话))
    except Exception as e:
        print("%s 炸 %s: %s" % (天, type(e).__name__, str(e)[:90]))
