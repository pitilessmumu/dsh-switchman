# coding: utf-8
"""在会话日志里找「轴的草稿」：一条里同时有「做了什么：」和「聊了什么：」的那种。
按天统计，并抽一份原文看形状。只读。"""
import os, sys, json, io, collections, datetime

工区 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(工区, ".dsh-switchman", "v3", "run"))
from 共用.册 import 段表

z = 段表._zstd模块()
路 = 段表._路们()["aef2fa70"]
TZ = datetime.timezone(datetime.timedelta(hours=8))

按天 = collections.Counter()      # 天 -> 行数（草稿条数）
批 = collections.Counter()        # 天 -> 记录条数
样 = []
n = 0
with z.ZstdDecompressor().stream_reader(open(路, "rb")) as f:
    for 行 in io.TextIOWrapper(f, encoding="utf-8"):
        n += 1
        if "做了什么：" not in 行 or "聊了什么" not in 行:
            continue
        try:
            r = json.loads(行)
        except Exception:
            continue
        ms = r.get("createdAt") or r.get("ts") or 0
        try:
            d = datetime.datetime.fromtimestamp(int(ms) / 1000, TZ).strftime("%Y-%m-%d")
        except Exception:
            d = "?"
        c = 行.count("做了什么：")
        按天[d] += c
        批[d] += 1
        if len(样) < 3 and c >= 3:
            样.append((d, 行.count("聊了什么"), 行[:1200]))
print("扫过", n, "条")
for d in sorted(按天):
    print(d, "记录", 批[d], "草稿行", 按天[d])
print("---- 样本 ----")
for d, k, t in 样:
    print("==", d, "聊了几次", k)
    print(t[:900].replace("\\n", " "))
    print()
