# -*- coding: utf-8 -*-
import os, sys
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 存储, 打分
con = 存储.开()
print("原话段 time =", con.execute("SELECT time, sid, length(text) FROM segments WHERE anchor='aef2fa70-2642'").fetchone())
q = "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗"
rows = con.execute("SELECT anchor, time, length(text), substr(text,1,60) FROM segments WHERE time >= ? AND time <= ? AND sid NOT LIKE 'ac%' ORDER BY time",
                   ('2026-11-05 16:34:00', '2026-11-05 17:27:59')).fetchall()
print("窗 16:34-17:27 里 %d 段：" % len(rows))
for a, t, n, head in rows:
    print("   %s %s len=%s｜%s" % (a, t, n, (head or "").replace("\n", " ")[:50]))
长 = [r for r in rows if (r[2] or 0) >= 40]
print("过长度闸的 %d 段" % len(长))
if 长:
    txt = [con.execute("SELECT text FROM segments WHERE anchor=?", (r[0],)).fetchone()[0][:240] for r in 长]
    print("rerank:", [round(float(x), 3) for x in 打分.rerank(q, txt)])
con.close()
