# -*- coding: utf-8 -*-
import os, sys
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 找相关, 存储
con = 存储.开()
t = con.execute("SELECT text FROM segments WHERE anchor='ac000005-016'").fetchone()[0]
窗 = 找相关._条目时间窗(t)
print("解析出窗 %d 个：" % len(窗), 窗[:6])
q = "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"
segs = [{"anchor": "ac000005-016", "text": t}]
原 = 找相关._抽屉原话(q, segs)
print("取回原话", len(原), "段")
# 手工看看窗里有没有原话
for 起, 止 in 窗[:8]:
    rows = con.execute("SELECT anchor, len(text) FROM segments WHERE time >= ? AND time <= ? AND sid NOT LIKE 'ac%' ORDER BY time", (起, 止)).fetchall()
    print("  窗 %s ~ %s → %d 段 %s" % (起, 止, len(rows), [r[0] for r in rows[:4]]))
con.close()
