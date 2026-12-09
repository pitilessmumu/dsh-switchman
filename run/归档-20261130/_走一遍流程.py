# -*- coding: utf-8 -*-
"""通用卷① 走一遍流程：挑东西 → 拆问 → 逐问再嚼再问。只记落点，不判分。"""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块"))
from 共用.册 import 找相关, 咀嚼  # noqa: E402

原句 = "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗"
锚 = "2f86d109-031"

print("【纸面】", 原句, flush=True)
嚼 = 咀嚼.嚼(原句)
定 = 咀嚼.分析(嚼)
print("\n【第一步 挑东西】词：", (嚼 or {}).get("词"), flush=True)
print("           指代：", (嚼 or {}).get("指代"), " 时间：", (嚼 or {}).get("时间"), flush=True)
print("           归谁：", (定 or {}).get("归谁"), " 依据：", (定 or {}).get("依据"), flush=True)

拆 = [
    ("a 同一个文件", "任务清单 是不是同一个文件"),
    ("b 硬链接", "任务清单 硬链接 断了"),
    ("c 那个蓝色清单", "DeepSeek 蓝色能点开的清单"),
]
for 名, q in 拆:
    t = time.time()
    r = 找相关.search(q, k=8) or {}
    segs = r.get("segs") or []
    中 = 锚 in [s.get("anchor") for s in segs]
    print("\n【第二步 拆问 %s】%s  [route=%s 段=%d %.0fs] 锚在内=%s"
          % (名, q, r.get("route"), len(segs), time.time() - t, 中), flush=True)
    for s in segs[:4]:
        print("    %s | %s | %.2f | %s" % (s.get("anchor"), s.get("time"),
                                           float(s.get("rerank") or 0),
                                           (s.get("text") or "").replace("\n", " ")[:44]), flush=True)
