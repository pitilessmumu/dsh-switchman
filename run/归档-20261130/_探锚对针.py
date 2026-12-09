# coding: utf-8
"""探针：原话锚点（aef2fa70-1948 这种）能不能对上柜里那根针的（天，段）。

对得上，「这道题该不该进抽屉」就有真值了——锚那句话在哪一格，那一格就是该指的格。
对不上，分拣尺子就只能记观测量、不敢自称真值。只读，不调模型。
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 共用.册 import 抽屉, 存储  # noqa: E402
from 模块 import 量具  # noqa: E402

柜 = 抽屉.读()
print("柜：%d 格 / %d 根针" % (len(柜.get("格") or []), len(柜.get("针") or [])))
k0 = (柜.get("针") or [None])[0]
print("一根针长这样：%s" % (k0,))

con = 存储.connect()
锚们 = [c.get("锚") for c in 量具.CASES if c.get("锚")]
锚们 += ["2f86d109-031", "aef2fa70-2642", "2f86d109-046"]
for a in 锚们:
    row = con.execute("SELECT time, sid, page_key FROM segments WHERE anchor=?", (a,)).fetchone()
    if not row:
        print("  %-18s 库里没有这条锚" % a)
        continue
    t, sid, pk = row
    天 = (t or "")[:10]
    撞 = [k for k in (柜.get("针") or [])
          if str(k.get("sid") or "") == str(sid or "")
          and k.get("天") == 天
          and str(k.get("轴起") or "") <= t <= str(k.get("轴止") or "9")]
    print("  %-18s time=%s sid=%s → 撞上 %d 根针 %s"
          % (a, t, sid, len(撞), [(k.get("天"), k.get("段"), k.get("格")) for k in 撞][:3]))
con.close()
