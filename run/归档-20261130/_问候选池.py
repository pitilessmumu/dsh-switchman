# -*- coding: utf-8 -*-
"""关键一问：原话段是被「候选池漏掉」还是「重排压下去」？决定修法完全不同。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
from 共用.册 import 存储, 候选池

CASES = [
    ("zstd", "会话原文是压缩的，怎么解开的", "aef2fa70-1948"),
    ("桥停摆", "桥跑一阵就不动了", "933e0d52-009"),
    ("SQLite", "记忆索引库用什么存的", "122f3a3c-040"),
    ("重启带对象", "木木说重启的时候我得先问什么", "d3a077d1-036"),
    ("先查轮子", "加新功能之前先干什么", "181ff755-016"),
]
for 名, q, 锚 in CASES:
    try:
        池们, _ev, _字, _ic = 候选池.candidates(q)
        池 = [s.get("anchor") for s in 池们]
        字 = [s.get("anchor") for s in _字]
        ac = sum(1 for a in 池 if (a or "").startswith("ac"))
        print("%s 池=%d(字面%d) ac段=%d 原话在池=%s 原话在字面=%s"
              % (名, len(池), len(字), ac,
                 (池.index(锚) + 1) if 锚 in 池 else "不在",
                 (字.index(锚) + 1) if 锚 in 字 else "不在"))
    except Exception as e:
        print("%s 崩：%s: %s" % (名, type(e).__name__, e))
