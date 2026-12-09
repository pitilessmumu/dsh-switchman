# -*- coding: utf-8 -*-
"""懒加载证据 + 跳过表冒烟（一次真问题，省一次全跑）。"""
import sys
import time

t0 = time.time()
import run.共用.册.找相关 as m  # noqa: E402

print("import 耗时 %.3f 秒" % (time.time() - t0))
for 名 in ("onnxruntime", "tokenizers", "numpy"):
    print("  import 后 %-12s 在 sys.modules 里：%s" % (名, 名 in sys.modules))
print("  打分._sess 还是 None：%s" % (m.打分._sess is None))

t0 = time.time()
r = m.search("换壳的时候要注意什么", k=8)
print("第一问 route=%s 段=%d 耗时 %.1f 秒" % (r.get("route"), len(r.get("segs") or []),
                                          time.time() - t0))
头 = (r.get("segs") or [{}])[0]
print("  第一条 %s score=%s rerank=%s" % (头.get("anchor"), 头.get("score"), 头.get("rerank")))
for 名 in ("onnxruntime", "tokenizers"):
    print("  真问之后 %-12s 在 sys.modules 里：%s" % (名, 名 in sys.modules))
print("  跳过 条数：%d" % len(r.get("跳过") or []))

# 响铃出错 -> 记一条进「跳过」（这是新口径，老版只会打一行 stderr）
def 坏响铃(q, res):
    raise RuntimeError("故意坏掉")


r2 = m.search("换壳的时候要注意什么", k=3, 响铃=坏响铃)
print("响铃坏了：跳过=%s" % (r2.get("跳过"),))
print("  结果没被带崩：route=%s 段=%d" % (r2.get("route"), len(r2.get("segs") or [])))
