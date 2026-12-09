# -*- coding: utf-8 -*-
"""诊断：7 条空手的题，到底是「没取回到」还是「取回了排在后面」，顺带看抽屉层进没进门。"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
from 共用.册 import 存储, 找相关, 定位, 咀嚼

CASES = [
    ("zstd 多帧", "会话原文是压缩的，怎么解开的", "aef2fa70-1948"),
    ("桥停摆", "桥跑一阵就不动了", "933e0d52-009"),
    ("四份记忆", "记忆里哪几份是不能忘的", "d3a077d1-003"),
    ("不留回退", "能不能留个本地回退兜底", "899837dd-019"),
    ("SQLite", "记忆索引库用什么存的", "122f3a3c-040"),
    ("重启带对象", "木木说重启的时候我得先问什么", "d3a077d1-036"),
    ("先查轮子", "加新功能之前先干什么", "181ff755-016"),
]

db = 存储.connect()
页 = {}
for _n, _q, a in CASES:
    r = db.execute("SELECT page_key FROM segments WHERE anchor=?", (a,)).fetchone()
    页[a] = r[0] if r else ""
db.close()

for 名, q, 锚 in CASES:
    print("\n=== %s  锚=%s  页=%s" % (名, 锚, 页[锚]))
    try:
        r = 找相关.search(q, k=20)
        段们 = [s.get("anchor") for s in (r.get("segs") or [])]
        同页 = [i + 1 for i, a in enumerate(段们) if 页[锚] and 页.get(a) == 页[锚]]
        print("  挑段：route=%s 段=%d 原话锚排名=%s 同页段排名=%s"
              % (r.get("route"), len(段们),
                 (段们.index(锚) + 1) if 锚 in 段们 else "不在前20",
                 同页 or "无"))
        print("  前5：%s" % "、".join(段们[:5]))
    except Exception as e:
        print("  挑段崩：%s: %s" % (type(e).__name__, e))
    try:
        嚼果 = 咀嚼.嚼(q)
        r1 = 定位.route(q, 嚼过=嚼果)
        print("  抽屉：cells=%s skipped=%s track=%s" % (r1.get("cells"), r1.get("skipped"), r1.get("track")))
    except Exception as e:
        print("  抽屉崩：%s: %s" % (type(e).__name__, e))
