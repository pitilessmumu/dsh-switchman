# coding: utf-8
"""只查一件事：2026-11-06 05.21-05.23（2d7ec9a9）到底有没有对话。

1. 切段 原样跑一次，看抛什么。
2. 直接看这份会话日志 ±：头一条、末一条、05:00-05:30 之间有哪几条记录（时间 + 类型 + 少量正文）。
"""
import datetime
import io
import json
import os
import re
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "v3", "run")))

import 共用
from 共用.册 import 页

TZ = datetime.timezone(datetime.timedelta(hours=8))

try:
    果 = 共用.调("切段", "2026-11-06", "2d7ec9a9", "05:21", "05:23",
                 落盘=os.path.join(os.path.dirname(os.path.abspath(__file__)), "_05.21" ))
    print("切段成功：%r" % ({"段名": 果["段名"], "记录": 果["记录"], "对话条": 果["对话条"],
                          "思考块": 果["思考块"], "问题": 果["问题"]},))
except Exception as e:
    print("切段抛了：%s: %s" % (type(e).__name__, e))

路 = 页.找日志("2d7ec9a9")
print("日志：%s" % 路)

条们 = []
import zstandard as zstd
with open(路, "rb") as fh:
    with zstd.ZstdDecompressor().stream_reader(fh) as rd:
        for 行 in io.TextIOWrapper(rd, encoding="utf-8", errors="replace"):
            if not 行.strip():
                continue
            try:
                条 = json.loads(行)
            except Exception:
                continue
            条们.append(条)
条们.sort(key=lambda o: (o.get("time") or 0, o.get("seq") or 0))


def 时刻(ms):
    return datetime.datetime.fromtimestamp((ms or 0) / 1000, TZ).strftime("%m-%d %H:%M:%S")


print("这份日志共 %d 条；头 %s；末 %s" % (len(条们), 时刻(条们[0].get("time")), 时刻(条们[-1].get("time"))))
lo = datetime.datetime(2026, 11, 6, 4, 40, tzinfo=TZ).timestamp() * 1000
hi = datetime.datetime(2026, 11, 6, 5, 40, tzinfo=TZ).timestamp() * 1000
print("04:40-05:40 之间的记录：")
for 条 in 条们:
    t = 条.get("time") or 0
    if not (lo <= t <= hi):
        continue
    d = 条.get("data") or {}
    src = ((d.get("source") or {}).get("kind") or "") if isinstance(d, dict) else ""
    print("  %s seq=%s %-22s src=%s" % (时刻(t), 条.get("seq"), str(条.get("type"))[:22], src))
