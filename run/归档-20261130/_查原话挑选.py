# -*- coding: utf-8 -*-
import os, sys, traceback
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 找相关, 存储, 切词

q16 = "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"
q11 = "能不能留个本地回退兜底"
for q, 锚 in ((q16, "ac000005-016"), (q11, "ac000005-011")):
    print("=" * 70)
    print(q[:30])
    t = 存储.开().execute("SELECT text FROM segments WHERE anchor=?", (锚,)).fetchone()[0]
    窗 = 找相关._条目时间窗(t)
    print("  窗 %d 个 %s" % (len(窗), 窗[:3]))
    try:
        print("  terms:", [w for w in 切词.terms(q)][:12])
        print("  实词:", [w for w in 切词.terms(q) if not 切词.is_func_word(w)][:12])
    except Exception:
        traceback.print_exc()
    try:
        原 = 找相关._抽屉原话(q, [{"anchor": 锚, "text": t}])
        print("  原话 %d 段" % len(原))
        for c in 原:
            print("    ", c["anchor"], round(c["词面分"], 2), c["命中词"][:6])
    except Exception:
        traceback.print_exc()
