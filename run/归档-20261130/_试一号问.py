# -*- coding: utf-8 -*-
"""单问试：哪一句能把 2f86d109-031 捞出来。"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 找相关  # noqa: E402

for q in ["deepseek 上面那个蓝色能点开的任务清单", "任务清单 同一个 文件",
          "deepseek 任务清单", "蓝色 能点开 任务清单"]:
    r = 找相关.search(q, k=8)
    segs = r.get("segs") or []
    print("\n问：%s → route=%s 段=%d" % (q, r.get("route"), len(segs)))
    for s in segs[:5]:
        print("   ", s.get("anchor"), "|", re.sub(r"\s+", " ", s.get("text") or "")[:60])
