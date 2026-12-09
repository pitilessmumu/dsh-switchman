# -*- coding: utf-8 -*-
"""清子袋：把「老到不可能再用」的子代理会话整目录挪进备份区（只挪不删，可原样挪回）。

用法：
    python 探子袋-清理.py            # 干跑，只报数
    python 探子袋-清理.py --动       # 真挪
判据：origin=subagent 且 createdAt 早于 2026-11-10 00:00（本地）。
主会话（origin 不是 subagent，或老档没有 origin）一律不动。
"""
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

import zstandard as zstd

会话根 = Path(os.path.expanduser(r"~\.dsh\sessions"))
目标 = 会话根 / "--C-Users-user-Documents-deepseek-harness-default-workspace--"
备份 = Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\子袋-20261114-闲置")
截止 = datetime(2026, 11, 10, 0, 0).timestamp() * 1000
d = zstd.ZstdDecompressor()

动 = "--动" in sys.argv
选 = []
总 = 0
for p in sorted(目标.glob("*/session.v4.jsonl.zstd")):
    with open(p, "rb") as f:
        raw = f.read()
    try:
        txt = d.decompress(raw, max_output_size=65536).decode("utf-8", "replace")
    except Exception:
        try:
            txt = d.decompress(raw).decode("utf-8", "replace")
        except Exception:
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
    if not o or o.get("origin") != "subagent":
        continue
    ts = o.get("createdAt") or 0
    if ts >= 截止:
        continue
    选.append(p.parent)
    总 += p.stat().st_size

print(f"要挪 {len(选)} 个，占 {总/1024/1024:.1f} MB；留在原处 {503-len(选)} 个")
if not 动:
    print("干跑，没动。要真挪加 --动")
    sys.exit(0)

备份.mkdir(parents=True, exist_ok=True)
(备份 / "读我.txt").write_text(
    "这里是从 ~/.dsh/sessions 挪出来的老子代理会话（origin=subagent，创建于 2026-11-10 之前）。\n"
    "只是整目录挪过来，没删没改：原样挪回\n"
    "  C:\Users\user\\.dsh\\sessions\\--C-Users-user-Documents-deepseek-harness-default-workspace--\\\n"
    "就恢复原状。清理由 2026-11-14 木木说「不用的稍微清一清」触发。\n",
    encoding="utf-8")
成 = 0
败 = []
for 目录 in 选:
    try:
        shutil.move(str(目录), str(备份 / 目录.name))
        成 += 1
    except Exception as e:
        败.append(f"{目录.name}: {e}")
print(f"挪走 {成} 个；失败 {len(败)}")
for x in 败[:5]:
    print(" ", x)
