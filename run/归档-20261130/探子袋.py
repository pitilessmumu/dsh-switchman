# -*- coding: utf-8 -*-
"""只读统计：子代理会话有多少、多大、多老。"""
import json
import os
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import zstandard as zstd

根 = Path(os.path.expanduser(r"~\.dsh\sessions"))
目标 = 根 / "--C-Users-user-Documents-deepseek-harness-default-workspace--"
档 = sorted(目标.glob("*/session.v4.jsonl.zstd"))
d = zstd.ZstdDecompressor()
现在 = datetime.now(timezone.utc)

起 = Counter()
大小 = defaultdict(int)
个数 = Counter()
父 = Counter()
月 = Counter()
for p in 档:
    with open(p, "rb") as f:
        raw = f.read()
    try:
        txt = d.decompress(raw, max_output_size=65536).decode("utf-8", "replace")
    except Exception:
        try:
            txt = d.decompress(raw).decode("utf-8", "replace")
        except Exception as e:
            print("坏档", p.parent.name, e)
            continue
    o = None
    for line in txt.splitlines():
        try:
            j = json.loads(line)
        except Exception:
            continue
        if j.get("type") == "session":
            o = j
            break
    if not o:
        print("无头", p.parent.name)
        continue
    org = o.get("origin") or "?"
    起[org] += 1
    大小[org] += p.stat().st_size
    个数[org] += 1
    if org != "subagent":
        父[o.get("id")] += 1
    else:
        父[o.get("parentSession")] += 1
    ts = o.get("createdAt")
    if ts:
        t = datetime.fromtimestamp(ts / 1000, timezone.utc)
        月[(org, t.astimezone().strftime("%Y-%m-%d"))] += 1

print("总数", len(档))
for k in 起:
    print(f"{k}\t{起[k]} 个\t{大小[k]/1024/1024:.1f} MB")
print("--- 按天（只列近 12 天） ---")
天 = sorted({k[1] for k in 月})
for day in 天[-12:]:
    row = " ".join(f"{o}={月[(o, day)]}" for o in 起 if 月[(o, day)])
    print(day, row)
print("--- 子代理最多的父会话前 8 ---")
sub = {k: v for k, v in 父.items() if k and k.startswith("session-")}
for k, v in sorted(sub.items(), key=lambda x: -x[1])[:8]:
    print(v, k)
print("父会话去重数", len([k for k in sub]))
