# -*- coding: utf-8 -*-
"""复审用：route 老名字导出、axis 名字、hybrid 两处 piece 异常兜底。只读（不改库）。"""
import os
import sys

v3 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3"
sys.path.insert(0, v3)
os.chdir(v3)
os.environ.setdefault("SECT_ON", "0")

import route  # noqa: E402
import axis  # noqa: E402

print("route 行数", len(open("route.py", encoding="utf-8").read().splitlines()))
for n in ("piece", "_day_segs", "parse_time", "parse_hours", "cells", "route", "route_sect",
          "RE_ACT", "HOURS", "RE_CLOCK", "CN_HOUR", "RE_VAGUE", "STRONG", "WIN_MAX", "DB"):
    print("  route.%-14s %s" % (n, "有" if hasattr(route, n) else "没有"))
print("axis.window/lane_on/rows/tag/_min:",
      [hasattr(axis, n) for n in ("window", "lane_on", "rows", "tag", "_min")])
print("route.piece 就是 时间片.piece:",
      route.piece is __import__("run.共用.册.时间片", fromlist=["piece"]).piece)

import hybrid  # noqa: E402

# 1) _locate 里 时间片 抛异常：要兜住、继续走后面的门
calls = []
hybrid._route_answer = lambda q: calls.append("抽屉") or None
def 炸(*a, **k):
    raise RuntimeError("假装时间片坏了")
hybrid.时间片.piece = 炸
hybrid._sect_answer = lambda q: calls.append("册节") or None
r = hybrid._locate("11月4号早上6点聊了什么")
print("_locate 时间片炸时：返回=%r，走过的门=%s（0=抽屉,1=册节）" % (r, calls))

# 2) _search_impl 里 时间片 抛异常：要兜住、继续普通检索
hybrid._check_index_fresh = lambda: None
hybrid._search = lambda q, **k: {"q": q, "route": "假检索", "segs": []}
r2 = hybrid._search_impl("11月4号早上6点聊了什么")
print("_search_impl 时间片炸时：返回 route=%r" % (r2.get("route") if isinstance(r2, dict) else r2))
