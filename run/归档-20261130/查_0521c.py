# coding: utf-8
"""2d7ec9a9：05:21-05:23:42 这个窗口里到底有没有记录（看 seq 849-853 的时间）。"""
import datetime
import io
import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "v3", "run")))

from 共用.册 import 页
import zstandard as zstd

TZ = datetime.timezone(datetime.timedelta(hours=8))
路 = 页.找日志("2d7ec9a9")
条们 = []
with open(路, "rb") as fh:
    with zstd.ZstdDecompressor().stream_reader(fh) as rd:
        for 行 in io.TextIOWrapper(rd, encoding="utf-8", errors="replace"):
            if 行.strip():
                try:
                    条们.append(json.loads(行))
                except Exception:
                    pass
条们.sort(key=lambda o: (o.get("seq") or 0))
for 条 in 条们:
    s = 条.get("seq") or 0
    if 845 <= s <= 855:
        t = datetime.datetime.fromtimestamp((条.get("time") or 0) / 1000, TZ)
        print("seq=%s  %s  %s" % (s, t.strftime("%m-%d %H:%M:%S"), 条.get("type")))
