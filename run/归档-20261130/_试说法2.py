# -*- coding: utf-8 -*-
"""在检索内层（重排那一层）试「原文里的说法」——扩问换出来的问法就是走这一层。

只读。输出 .dsh-switchman\run\_试说法2.out.txt（每句一行，落一句刷一次）
"""
import io
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
from 共用.册 import 存储, 找相关  # noqa: E402

CASES = [
    ("zstd", "aef2fa70-1948", [
        "自动保存", "防呆设计", "一帧不缺", "魔数 帧边界 切错了", "校验没过 两帧",
        "压缩的会话原文 解开",
    ]),
    ("桥停摆", "933e0d52-009", [
        "单次启动上限 20 条", "之后不再投递", "语音并未发送到你这里", "桥停摆",
        "上限 20 条 能解决吗",
    ]),
    ("SQLite", "122f3a3c-040", [
        "mysl 数据库", "关键字查询", "正经数据库", "不是 MySQL 是 SQLite",
        "记忆 装一个数据库",
    ]),
    ("重启带对象", "d3a077d1-036", [
        "重启两个字一定带对象", "本底重启", "重启要带对象 哪个东西",
        "以后这个重启 明确区分",
    ]),
    ("先查轮子", "181ff755-016", [
        "先查轮子再加轮子", "手搓一个轮子", "已经有轮子", "避免重复 轮子",
    ]),
]

db = 存储.connect()
页 = dict(db.execute("SELECT anchor, page_key FROM segments"))
db.close()

out = io.open(os.path.join(os.path.dirname(__file__), "_试说法2.out.txt"), "w", encoding="utf-8")
t0 = time.time()
for 名, 锚, 试们 in CASES:
    目标页 = 页.get(锚)
    out.write("=" * 66 + "\n%s  目标页 %s\n" % (名, 目标页))
    out.flush()
    for q in 试们:
        t = time.time()
        try:
            r = 找相关._search(q, k=8)
            段们 = [s.get("anchor") for s in ((r or {}).get("segs") or [])]
            同页 = [i + 1 for i, a in enumerate(段们) if 页.get(a) == 目标页]
            top = (r or {}).get("top")
            out.write("  %-26s 段=%-2d 原锚排=%-3s 同页=%-6s top=%-6s %.1fs\n" % (
                q, len(段们),
                (段们.index(锚) + 1) if 锚 in 段们 else "-",
                str(同页 or "-"), top, time.time() - t))
        except Exception as e:
            out.write("  %-26s 崩：%s: %s\n" % (q, type(e).__name__, e))
        out.flush()
    out.write("\n")
out.write("总耗时 %.0f 秒\n" % (time.time() - t0))
out.close()
print("写完 _试说法2.out.txt")
