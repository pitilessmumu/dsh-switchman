# -*- coding: utf-8 -*-
"""同一段原文被几根针同时认领？如果一撞就是四五根，那「分拣」在定义上就没答案。"""
import json, os, sys
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 抽屉, 存储
from 模块 import 量具
柜 = 抽屉.读()
con = 存储.开()
针们 = 柜.get("针") or []
名 = {(int(g["x"]), int(g["y"])): g.get("名") for g in (柜.get("格") or [])}
for c in 量具.CASES:
    锚 = c.get("锚")
    if not 锚:
        continue
    row = con.execute("SELECT time, sid FROM segments WHERE anchor=?", (锚,)).fetchone()
    if not row or not row[0]:
        continue
    t, sid = row
    ks = [k for k in 针们 if str(k.get("sid") or "") == str(sid) and k.get("天") == t[:10]
          and str(k.get("轴起") or "") <= t <= str(k.get("轴止") or "9999")]
    窗 = sorted(set("%s~%s" % (k.get("轴起"), k.get("轴止")) for k in ks))
    格s = sorted(set(名.get((int(x[0]), int(x[1])), "?") for k in ks for x in (k.get("格") or [])))
    print("%-10s %s 针%-2d 窗%-2d 格%-2d %s"
          % (锚[-10:], t[11:19], len(ks), len(窗), len(格s), "／".join(格s)[:56]))
    if len(窗) > 1:
        print("            窗：" + " , ".join(窗[:6]))
con.close()
