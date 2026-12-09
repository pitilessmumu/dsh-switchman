# coding: utf-8
"""2d7ec9a9 在 05:00-05:30 之间的记录，逐条（seq / 时间 / 类型 / 来源 / 正文头 40 字）。"""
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
条们.sort(key=lambda o: (o.get("time") or 0, o.get("seq") or 0))


def 时刻(ms):
    return datetime.datetime.fromtimestamp((ms or 0) / 1000, TZ).strftime("%m-%d %H:%M:%S")


def 正文(条):
    d = 条.get("data") or {}
    if not isinstance(d, dict):
        return ""
    c = d.get("content")
    if isinstance(c, list):
        return " ".join(str(x.get("text") or "") for x in c if isinstance(x, dict))[:40]
    m = d.get("message") or {}
    c2 = m.get("content") if isinstance(m, dict) else None
    if isinstance(c2, list):
        return " ".join(str(x.get("text") or "") for x in c2 if isinstance(x, dict))[:40]
    return ""


lo = datetime.datetime(2026, 11, 6, 4, 40, tzinfo=TZ).timestamp() * 1000
hi = datetime.datetime(2026, 11, 6, 5, 40, tzinfo=TZ).timestamp() * 1000
for 条 in 条们:
    t = 条.get("time") or 0
    if not (lo <= t <= hi):
        continue
    d = 条.get("data") or {}
    src = ((d.get("source") or {}).get("kind") or "") if isinstance(d, dict) else ""
    ty = str(条.get("type"))
    if ty in ("user/message", "assistant/message", "session/title", "turn/start", "turn/end"):
        print("%s seq=%-5s %-20s src=%-15s %s" % (时刻(t), 条.get("seq"), ty, src, 正文(条)))
