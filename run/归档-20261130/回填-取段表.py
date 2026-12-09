# -*- coding: utf-8 -*-
"""历史回填 20261120-1932：取两天日志界段表候选（只读），落 json 供挑段。"""
import json
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3"))
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

from 共用.册 import 段表  # noqa: E402

出 = {}
for 天 in ("2026-11-19", "2026-11-20"):
    行们 = 段表.日志表(天)
    页根 = os.path.join(根, "记忆", 天)
    页们 = sorted([d for d in os.listdir(页根)
                   if os.path.isdir(os.path.join(页根, d))]) if os.path.isdir(页根) else []
    出[天] = {
        "页目录": 页们,
        "行": [{k: 行.get(k) for k in ("号", "号源", "天", "壳", "起", "止", "真末",
                                       "未完", "起源", "止源", "起字", "止字", "真末字",
                                       "止疑", "页起差", "页起疑", "页轴不合")}
               for 行 in 行们],
    }
with open(os.path.join(根, ".dsh-switchman", "run", "回填-段表.json"), "w", encoding="utf-8") as f:
    json.dump(出, f, ensure_ascii=False, indent=2)
print("ok")
