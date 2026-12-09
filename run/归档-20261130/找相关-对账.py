# -*- coding: utf-8 -*-
"""找相关 搬前/搬后逐键对账：同一批问题，跑同一个模块的 search()，落成 json。

用法（cwd = v3，PYTHONPATH = v3）：
    python ..\..\tools\找相关-对账.py 基线           # 老 hybrid
    python ..\..\tools\找相关-对账.py 搬后           # 新册
两个文件放 tools\找相关-基线.json / 找相关-搬后.json。
"""
import importlib
import json
import os
import sys
import time

os.environ.setdefault("DSH_NO_AUTOREBUILD", "1")   # 别在背后重建索引：一边写一边读，两次分数不可比

HERE = os.path.dirname(os.path.abspath(__file__))
QS = [
    ("换壳的时候要注意什么", {}),
    ("球跑一阵就不动了", {}),
    ("今天天气怎么样", {}),
    ("推荐几部电影", {}),
    ("为什么现在不自动换壳了", {}),
    ("11月4号早上6点聊了什么", {}),
    ("改过几次赛道", {}),
    ("悬浮球是什么", {}),
    ("侧键当初为什么要做", {}),
    ("PHP 数组怎么排序", {}),
    ("记忆索引库用什么存的", {}),
    ("明天股票会涨吗", {}),
    ("改完记忆结构怎么知道没搜漏", {}),
    ("换壳的时候要注意什么", {"rerank": False}),   # --关
    ("今天天气怎么样", {"rerank": False}),          # --关
]


def main():
    阶段 = sys.argv[1] if len(sys.argv) > 1 else "基线"
    响铃 = None
    if 阶段 == "基线":
        mod = importlib.import_module(sys.argv[2] if len(sys.argv) > 2 else "hybrid")
        出口 = os.path.join(HERE, "找相关-基线.json")
    else:
        mod = importlib.import_module("run.共用.册.找相关")
        出口 = os.path.join(HERE, "找相关-搬后.json")
        # 老版在 search() 里自己 import 鸣铃 响铃；新版改成调用方注入。
        # 对账时把同一个可调用递进去，这样连 res["bells"] 都能逐字对上。
        import 鸣铃
        响铃 = 鸣铃.rings
    out = {}
    for i, (q, kw) in enumerate(QS, 1):
        t0 = time.time()
        这次 = dict(kw)
        if 响铃 is not None:
            这次["响铃"] = 响铃
        try:
            r = mod.search(q, **这次)
            err = None
        except Exception as e:                       # noqa: BLE001
            r, err = None, "%s: %s" % (type(e).__name__, e)
        秒 = round(time.time() - t0, 1)
        out["%02d %s%s" % (i, q, "" if not kw else " --关")] = {
            "q": q, "kw": kw, "秒": 秒, "err": err, "res": r}
        print(i, q, kw, 秒, "err" if err else (r or {}).get("route"),
              len((r or {}).get("segs") or []), flush=True)
    with open(出口, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print("写到", 出口)


if __name__ == "__main__":
    main()
