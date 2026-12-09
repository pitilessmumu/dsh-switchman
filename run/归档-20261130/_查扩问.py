# -*- coding: utf-8 -*-
"""① 那题：扩问/咀嚼都给这口语句子出了什么，看噪声是在哪一步带进去的。"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 扩问, 咀嚼, 计数问  # noqa: E402

q = "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗"
print("q =", q, flush=True)
print("\nalts：", flush=True)
for a in 扩问.alts(q):
    print("  -", a, flush=True)
print("\n说法备选(整句)：", 扩问.说法备选(q, 只整句=True), flush=True)
print("说法备选(全)：", 扩问.说法备选(q), flush=True)
try:
    print("\n计数问：", 计数问.判断(q), flush=True)
except Exception as e:
    print("\n计数问 崩", type(e).__name__, e, flush=True)
try:
    嚼 = 咀嚼.嚼(q)
    print("\n嚼.时间：", (嚼 or {}).get("时间"), flush=True)
    print("嚼 keys：", list((嚼 or {}).keys()), flush=True)
except Exception as e:
    print("\n嚼 崩", type(e).__name__, e, flush=True)
try:
    定 = 咀嚼.分析(q)
    print("\n分析：", 定, flush=True)
except Exception as e:
    print("\n分析 崩", type(e).__name__, e, flush=True)
