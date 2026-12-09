# -*- coding: utf-8 -*-
"""复审用：quiz 小冒烟——只走它自己的 run_one_hybrid 一条问，确认还调得到 找相关.search。"""
import os
import sys

T = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(os.path.dirname(T), "v3")
os.chdir(V3)
sys.path[:0] = [V3]
sys.argv = ["quiz.py"]
import quiz  # noqa: E402

print("quiz 模块里 search 来自:", quiz.找相关.__name__)
r = quiz.run_one_hybrid("悬浮球是什么", 3)
if r is None:
    print("run_one_hybrid 回了 None")
else:
    print("run_one_hybrid OK | route=", r.get("route"), "| segs=", len(r.get("segs") or []),
          "| 第一条=", (r.get("segs") or [{}])[0].get("anchor"))
print("quiet_verdict(反向题) =", quiz.quiet_verdict({"q": "明天股票会涨吗", "tip": "x"},
                                                    {"route": "安静", "segs": []}, "混", 3))
