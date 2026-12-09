# -*- coding: utf-8 -*-
"""查抽屉为什么对四道口语题零认格：先看格表，再逐题看判格原始返回。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 定位, 外呼  # noqa: E402

题们 = [
    ("①任务清单蓝色", "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗"),
    ("②智普输出慢", "智普的输出怎么这么慢 这个情况是不是以前发生过 我们说过该法"),
    ("③中文结构", "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"),
    ("④桌宠融合", "我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗"),
]

print("密钥在：", bool(外呼.密钥()), flush=True)
warn = []
cs = 定位.cells(告警=warn)
print("格数：", len(cs), " warn=", warn, flush=True)
for i, c in enumerate(cs, 1):
    print("  %2d %s | %s | alias=%s" % (i, c.get("anchor"), (c.get("head") or "")[:40],
                                        (c.get("alias") or [""])[0][:60]), flush=True)

for 名, q in 题们:
    t = time.time()
    warn2 = []
    try:
        picks = 定位.judge([q], 告警=warn2)
        print("\n%s  judge=%s  %.0fs  warn=%s" % (名, picks, time.time() - t, warn2), flush=True)
    except Exception as e:
        print("\n%s  judge 崩 %s: %s" % (名, type(e).__name__, e), flush=True)
    try:
        r = 定位.route(q)
        print("   route: cells=%s track=%s dates=%s skipped=%s note=%s" %
              (r.get("cells"), r.get("track"), r.get("dates"), r.get("skipped"), r.get("note")), flush=True)
        print("   warn:", getattr(r, "warn", None), flush=True)
    except Exception as e:
        print("   route 崩 %s: %s" % (type(e).__name__, e), flush=True)
