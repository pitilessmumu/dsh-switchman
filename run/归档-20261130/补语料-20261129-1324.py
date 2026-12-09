# -*- coding: utf-8 -*-
"""补语料断层：只跑流水线的「提料」「语料」两步（增量），索引库/语义/快照一概不碰。"""
import importlib
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
for p in (r".dsh-switchman\v3", r".dsh-switchman\v3\run"):
    if p not in sys.path:
        sys.path.insert(0, p)
流 = importlib.import_module("共用.册.流水线")
钟 = time.time()
try:
    成, 步们, 停 = 流.建(只=("提料", "语料"))
    print("成=%r 停在哪=%r 用时 %.1f 秒" % (成, 停, time.time() - 钟))
    for 步 in 步们:
        print("  ", type(步).__name__, str(步)[:300])
except Exception as e:
    print("炸：%s: %s" % (type(e).__name__, e))
