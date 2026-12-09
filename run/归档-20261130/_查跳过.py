# -*- coding: utf-8 -*-
"""③ 为什么整条走成时间轴：把 search 带回来的「跳过」表打出来。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 找相关  # noqa: E402

q = "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"
r = 找相关.search(q, k=8) or {}
print("route =", r.get("route"), " 段 =", len(r.get("segs") or []), flush=True)
print("note  =", r.get("note"), flush=True)
print("\n跳过表：", flush=True)
for x in (r.get("跳过") or []):
    print("  ", x, flush=True)
