# -*- coding: utf-8 -*-
import os
import re
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 找相关  # noqa: E402

for q in ["智谱 输出 慢", "外审 全量代码 超限", "外审 空转 二十分钟"]:
    r = 找相关.search(q)
    print("\n问：", q, "| route =", r.get("route"), "| segs", len(r.get("segs") or []), "| note:", r.get("note"))
    for h in (r.get("segs") or [])[:5]:
        print("  ", h.get("anchor"), "|", re.sub(r"\s+", " ", (h.get("text") or ""))[:80])
