# coding: utf-8
"""找轴的草稿：会话日志里 model 自己写的「做了什么：」那种行。只读。"""
import os, sys, json, io, re

工区 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(工区, ".dsh-switchman", "v3", "run"))
from 共用.册 import 段表

z = 段表._zstd模块()
路 = 段表._路们()["aef2fa70"]
print("日志", 路, os.path.getsize(路))

天 = sys.argv[1] if len(sys.argv) > 1 else "2026-11-17"
预览 = 0
形状 = None
n = 0
命中 = []
with z.ZstdDecompressor().stream_reader(open(路, "rb")) as f:
    for 行 in io.TextIOWrapper(f, encoding="utf-8"):
        n += 1
        try:
            r = json.loads(行)
        except Exception:
            continue
        if 形状 is None:
            形状 = list(r.keys())
            print("记录键：", 形状)
            print("样：", json.dumps(r, ensure_ascii=False)[:400])
        s = 行
        if "做了什么" in s:
            ts = r.get("ts") or r.get("time") or r.get("at") or ""
            if str(ts)[:10].replace("/", "-") == 天 or True:
                命中.append((str(ts), r.get("type") or r.get("kind") or "", len(s), s[s.find("做了什么") - 60:s.find("做了什么") + 120]))
        if n > 400000:
            break
print("行数", n, "命中", len(命中))
for x in 命中[:12]:
    print(x[0][:19], x[1], x[2], "|", x[3].replace("\\n", " ")[:150])
