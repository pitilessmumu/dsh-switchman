# -*- coding: utf-8 -*-
"""同一个问题，换成「当时的说法」再问一遍：如果通了，漏的不是排序，是说法。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
from 共用.册 import 存储, 找相关

CASES = [
    ("zstd", "会话原文是压缩的，怎么解开的", "zstd 两帧校验没过是我切错了 魔数", "aef2fa70-1948"),
    ("桥停摆", "桥跑一阵就不动了", "单次启动上限 20 条 之后不再投递", "933e0d52-009"),
    ("SQLite", "记忆索引库用什么存的", "不是 MySQL 是 SQLite", "122f3a3c-040"),
    ("重启带对象", "木木说重启的时候我得先问什么", "重启两个字一定带对象", "d3a077d1-036"),
    ("先查轮子", "加新功能之前先干什么", "先查轮子再加轮子", "181ff755-016"),
]
db = 存储.connect()
页 = dict(db.execute("SELECT anchor, page_key FROM segments"))
db.close()

for 名, 题面, 原话, 锚 in CASES:
    for 标, q in (("题面", 题面), ("原话说法", 原话)):
        try:
            r = 找相关.search(q, k=8)
            段们 = [s.get("anchor") for s in (r.get("segs") or [])]
            同页 = [i + 1 for i, a in enumerate(段们) if 页.get(a) == 页.get(锚)]
            print("%-6s %-4s route=%-6s 段=%d 原话排名=%s 同页=%s"
                  % (名, 标, r.get("route"), len(段们),
                     (段们.index(锚) + 1) if 锚 in 段们 else "-", 同页 or "-"))
        except Exception as e:
            print("%-6s %-4s 崩：%s" % (名, 标, type(e).__name__))
