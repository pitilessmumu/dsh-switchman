# -*- coding: utf-8 -*-
"""复审用：数登记条数（能调/还没搬），确认「找相关」进去了。只读。"""
import os
import sys

T = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(os.path.dirname(T), "v3")
os.chdir(V3)
sys.path[:0] = [V3, os.path.join(V3, "run")]
import 共用  # noqa: E402

q = 共用.清单()
print("能调", len(q["能调"]), "| 还没搬", len(q["还没搬"]), "| 旧名", len(q.get("旧名") or {}))
print("找相关 在能调:", "找相关" in q["能调"], "| 签名:", q["能调"].get("找相关", {}).get("要"))
print("名字表:", "、".join(sorted(q["能调"])))
