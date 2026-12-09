# -*- coding: utf-8 -*-
"""计一道题走完整条流水线要多久，顺手报解释器和题面。"""
import sys, time
print("解释器", sys.executable, "| prefix", sys.prefix)
try:
    import jieba
    print("jieba", jieba.__version__)
except Exception as e:
    print("jieba 不可用：", e)
from 模块.量具 import 通用原话, _一次
print("通用卷题面 %d 道" % len(通用原话))
for i, q in enumerate(通用原话[:4]):
    print("[%d] %s" % (i + 1, q[:60].replace("\n", " ")))
q = 通用原话[0]
t = time.time()
r = _一次(q)
print("第一道耗时 %.1f 秒，route=%s，段数=%s" % (time.time() - t, r.get("route"), len(r.get("segs") or [])))
