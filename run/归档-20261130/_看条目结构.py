# -*- coding: utf-8 -*-
"""抽屉条目里到底装了什么：有没有指回原话的锚点/时间窗。"""
import os, sys
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 存储
con = 存储.开()
for a in ("ac000005-016", "ac000005-028"):
    t = con.execute("SELECT text FROM segments WHERE anchor=?", (a,)).fetchone()[0]
    print("=" * 70)
    print(a, "长度", len(t), "行数", len(t.splitlines()))
    for ln in t.splitlines():
        s = ln.strip()
        if s:
            print("  |", s[:120])
con.close()
