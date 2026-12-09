# -*- coding: utf-8 -*-
"""直接调 _route_answer，跟 search 里那条路一模一样，看它为什么空手。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 找相关, 咀嚼  # noqa: E402

q = "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"
嚼 = 咀嚼.嚼(q)
定 = 咀嚼.分析(q)
print("嚼.时间 =", (嚼 or {}).get("时间"), flush=True)
print("定.归谁 =", (定 or {}).get("归谁"), flush=True)
跳过 = []
告警 = []
r = 找相关._route_answer(q, 嚼过=嚼, 定向=定, 跳过=跳过, 告警=告警)
print("_route_answer =", (r or {}).get("route"), " 段 =", len((r or {}).get("segs") or []), flush=True)
for s in ((r or {}).get("segs") or [])[:3]:
    print("   ", s.get("anchor"), (s.get("text") or "").replace("\n", " ")[:40], flush=True)
print("跳过 =", 跳过, flush=True)
print("告警 =", 告警, flush=True)
