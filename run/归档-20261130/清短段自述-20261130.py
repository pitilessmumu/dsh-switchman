"""第 54 条收尾：自述句只留长段的（≥240 字），短段那些清掉。

木木 2026-11-30 18:48 定的：自述句是长段的第二把尺子，短段不用——短段再配「自己的第一句」
等于同一段量两遍，多跑一次重排、分不涨、检索还慢。

先干跑看要清多少，带 --落 才真写（写前备份）。
"""
import io
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 派生件, 路径  # noqa: E402

门槛 = 240
落 = "--落" in sys.argv
扫 = 派生件.扫语料()
锚们 = 扫.get("锚") or {}
表路 = Path(路径.库v3()).parent / "selfdesc.json"
旧, 问 = 派生件._读自述(表路)
if 旧 is None:
    print("自述表读不动：", 问)
    raise SystemExit(2)
print("自述句现有 %d 条；语料里 %d 段；表在 %s" % (len(旧), len(锚们), 表路))

留, 清 = {}, []
for 锚, 句 in 旧.items():
    段 = 锚们.get(锚)
    if 段 is None or len(段.get("文") or "") >= 门槛:
        留[锚] = 句
    else:
        清.append(锚)
print("要清 %d 条（< %d 字），留 %d 条" % (len(清), 门槛, len(留)))

if not 落:
    print("干跑，没写")
    raise SystemExit(0)

派生件._备份(表路, None, "自述句-清短段")
派生件._原子写(表路, json.dumps(留, ensure_ascii=False, indent=1) + "\n")
print("写回：%d 条" % len(留))
