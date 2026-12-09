# -*- coding: utf-8 -*-
"""验抽屉交原话这一改：16 那道（判对格、原话在 11-05 16:57）本该交出原话。"""
import json, os, sys, time
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 找相关
from 模块 import 量具

账 = json.load(open(os.path.join(os.getcwd(), ".dsh-switchman", "state", "分拣尺-2026-11-18.json"), encoding="utf-8"))
行们 = {r["序"]: r for r in 账["行"]}
锚表 = 量具._锚表()
for 序 in (16, 11):
    r = 行们[序]
    q, 锚 = r["q"], r["锚"]
    t0 = time.time()
    b = 找相关.search(q, k=8)
    segs = b.get("segs") or []
    落点 = (segs[0].get("anchor") if segs else "-")
    层 = 1 if b.get("route") == "格定位" else 3
    print("=" * 70)
    print("【%02d】%s  (%.1fs)" % (序, q[:40], time.time() - t0))
    print("  route=%s 段数=%d 落点=%s 档=%s（原话段是 %s）"
          % (b.get("route"), len(segs), 落点,
             量具._档(落点, 锚, 锚表, 层) if 落点 != "-" else 0, 锚))
    print("  note=%s" % (b.get("note") or "")[:120])
    for s in segs[:4]:
        print("   %s%s｜%s" % ("[原话]" if s.get("抽屉原话") else "[摘要]",
                              (s.get("time") or "")[:16],
                              (s.get("text") or "").replace("\n", " ")[:100]))
