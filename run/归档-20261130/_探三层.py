# -*- coding: utf-8 -*-
"""探雷：一道题把三层原始返回 dump 出来，看结构（不改任何东西）。"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
import 共用

Q = "桌面上偶尔闪一下黑窗口"


def 简(x, 深=0):
    if isinstance(x, dict):
        return {k: 简(v, 深 + 1) for k, v in x.items() if k not in ("轴", "lines", "text")}
    if isinstance(x, list):
        return [简(v, 深 + 1) for v in x[:4]]
    if isinstance(x, str) and len(x) > 120:
        return x[:120] + "…"
    return x


t0 = time.time()
嚼果 = 共用.调("嚼", Q)
print("=== 嚼（%.1fs）\n%s" % (time.time() - t0, json.dumps(简(嚼果), ensure_ascii=False, indent=1)))

t0 = time.time()
try:
    r1 = 共用.调("认格", Q, 嚼过=嚼果)
    print("\n=== 层1 认格（%.1fs）\n%s" % (time.time() - t0, json.dumps(简(r1), ensure_ascii=False, indent=1)))
except Exception as e:
    print("\n=== 层1 认格 崩了：%s: %s" % (type(e).__name__, e))

t0 = time.time()
try:
    r2 = 共用.调("时间片", Q, 嚼过=嚼果)
    print("\n=== 层2 时间片（%.1fs）\n%s" % (time.time() - t0, json.dumps(简(r2), ensure_ascii=False, indent=1)))
except Exception as e:
    print("\n=== 层2 时间片 崩了：%s: %s" % (type(e).__name__, e))

t0 = time.time()
try:
    r3 = 共用.调("找相关", Q, k=8)
    print("\n=== 层3 找相关（%.1fs）\n%s" % (time.time() - t0, json.dumps(简(r3), ensure_ascii=False, indent=1)))
except Exception as e:
    print("\n=== 层3 找相关 崩了：%s: %s" % (type(e).__name__, e))
