# -*- coding: utf-8 -*-
"""探针：看柜里针长什么样，好抽三根做日审。只读不写。"""
import io
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, ".dsh-switchman", "v3"))
import 抽屉  # noqa: E402

柜 = 抽屉.读(抽屉.柜路径())
print("顶层键：", list(柜.keys()))
针 = 柜.get("针", [])
print("针数：", len(针))
if 针:
    print("单根键：", list(针[0].keys()))
    print("样例：")
    print(json.dumps(针[0], ensure_ascii=False)[:600])
print("---- 最后六根（段/格/锚/轮） ----")
for k in 针[-6:]:
    print(k.get("段"), "|", k.get("格"), "|锚", str(k.get("锚"))[:40], "|轮", k.get("轮"), "|", str(k.get("格名") or k.get("名") or "")[:20])
