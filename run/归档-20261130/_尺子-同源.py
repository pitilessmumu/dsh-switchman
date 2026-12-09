# -*- coding: utf-8 -*-
"""同源尺子：把模型判出的 ac000005 条目，按它自己那段的时间/sid 撞针，翻成柜格名，
再跟真值格比。纯本地，不调模型——只复用 分拣尺.out.txt 里已经记下的判出名。"""
import ast, os, sys, re
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
from 共用.册 import 抽屉, 定位, 存储

def 净(n):
    s = str(n or "").strip()
    return re.sub(r"[（(][^（）()]*架\s*\d+\.\d+[）)]\s*$", "", s).strip()

柜 = 抽屉.读()
con = 存储.开()
针们 = 柜.get("针") or []
名 = {(int(g["x"]), int(g["y"])): g.get("名") for g in (柜.get("格") or [])}

def 撞(t, sid):
    if not t or not sid:
        return set(), "无time/sid"
    天 = t[:10]
    k = [x for x in 针们 if str(x.get("sid") or "") == str(sid) and x.get("天") == 天
         and str(x.get("轴起") or "") <= t <= str(x.get("轴止") or "9999")]
    out = set()
    for x in k:
        for xy in (x.get("格") or []):
            out.add(净(名.get((int(xy[0]), int(xy[1]))) or "%s.%s" % (xy[0], xy[1])))
    return out, ("撞%d针" % len(k))

条目到格 = {}
for c in 定位.cells():
    row = con.execute("SELECT time, sid FROM segments WHERE anchor=?", (c["anchor"],)).fetchone()
    格们, 话 = 撞(*(row or (None, None)))
    条目到格[c["head"]] = (格们, 话, c["anchor"])

print("== 60 条抽屉条目 → 撞针 → 柜格名 ==")
n空 = 0
for h, (g, 话, a) in 条目到格.items():
    if not g:
        n空 += 1
    print("  %-40s %-8s %s" % (h[:38], 话, "／".join(sorted(g))[:40]))
print("（没撞上针的 %d 条）" % n空)
con.close()
