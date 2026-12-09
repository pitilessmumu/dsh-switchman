# -*- coding: utf-8 -*-
"""逐案追：把一道题从问题到最终落点的每一环摊开，看东西在哪一环掉的。
追四道：16（判对格却没答对）、02/11/12（答对了但不是抽屉接的）。
"""
import json, os, sys
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 抽屉, 存储, 定位, 咀嚼, 找相关
from 模块 import 量具

根 = os.path.join(os.getcwd(), ".dsh-switchman")
账 = json.load(open(os.path.join(根, "state", "分拣尺-2026-11-18.json"), encoding="utf-8"))
行们 = {r["序"]: r for r in 账["行"]}
柜 = 抽屉.读()
con = 存储.开()
锚表 = 量具._锚表()
名 = {(int(g["x"]), int(g["y"])): g.get("名") for g in (柜.get("格") or [])}


def 段(a):
    r = con.execute("SELECT time, sid, text FROM segments WHERE anchor=?", (a,)).fetchone()
    return r or (None, None, "")


for 序 in (16, 2, 11, 12):
    r = 行们[序]
    q, 锚 = r["q"], r["锚"]
    print("=" * 78)
    print("【%02d】%s" % (序, q))
    t, sid, txt = 段(锚)
    print("  原话段 %s %s｜%s" % (锚, t, (txt or "").replace("\n", " ")[:150]))
    print("  真值格：%s" % "／".join(r["真值格"]))
    print("  尺子记的：外呼=%s track=%s 判出名=%s → 翻成 %s" %
          (r.get("外呼"), r.get("track"), r.get("判出名"), r.get("判出格")))

    嚼 = 咀嚼.嚼(q)
    分 = 咀嚼.分析(嚼)
    print("  ① 咀嚼：归谁=%s 时间=%s 词=%s" %
          (分.get("归谁") if 分 else None, 嚼.get("时间") if 嚼 else None,
           (嚼.get("词") or [])[:14] if 嚼 else None))
    a = 定位.route(q, 嚼过=嚼, 定向=分)
    print("  ② 定位：外呼=%s track=%s cells=%s note=%s" %
          (a.get("外呼"), a.get("track"), a.get("cells"), (a.get("note") or "")[:160]))
    格anchor到名 = {c["anchor"]: c["head"] for c in (定位.cells() or [])}
    for c in (a.get("cells") or []):
        _, _, 条目正文 = 段(c)
        print("     抽屉条目 %s｜%s｜%s" % (c, 格anchor到名.get(c, "?")[:26],
                                     (条目正文 or "").replace("\n", " ")[:110]))
    b = 找相关.search(q, k=8)
    print("  ③ 生产：route=%s 段数=%d" % (b.get("route"), len(b.get("segs") or [])))
    for s in (b.get("segs") or [])[:2]:
        print("     落点 %s｜%s｜%s" % (s.get("anchor"), (s.get("time") or "")[:16],
                                    (s.get("text") or "").replace("\n", " ")[:110]))
    落点 = ((b.get("segs") or [{}])[0]).get("anchor") or "-"
    层 = 1 if b.get("route") == "格定位" else 3
    print("  ④ 档=%s（层%d，落点%s）" % (量具._档(落点, 锚, 锚表, 层) if 落点 != "-" else 0, 层, 落点))
con.close()
