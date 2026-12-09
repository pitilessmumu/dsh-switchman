# -*- coding: utf-8 -*-
"""复审用：同一批 15 问，跑 老件（备份树里的 hybrid.py）/ 新册（v3 run\\共用\\册\\找相关.py）。

用法（cwd 随意，脚本自己摆 sys.path）：
    python _复核_跑.py 老 [带响铃|不带响铃]
    python _复核_跑.py 新 [带响铃|不带响铃]
出口：tools\\_复核_老.json / _复核_新.json（res 原样，含 err）
"""
import importlib.util
import io
import json
import os
import sys
import time
import traceback

T = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(T)
V3 = os.path.join(根, "v3")
BAK = os.environ.get("OLD_TREE") or os.path.join(根, "backups", "WB-手术前留底-20261112-1041", "②V3工地手术前")
SB_DB = os.path.join(根, "sandbox-v3", "index", "v3.db")

os.environ["DSH_NO_AUTOREBUILD"] = "1"
os.environ["DB_INDEX"] = SB_DB          # 两份都钉同一个库：v3 沙箱库（不碰生产库）
# 备份树里的老 vec.py / rerank.py 按 HERE.parent.parent/memory-lab 找模型，摆回备份目录就找错；
# 显式钉回真模型目录（内容与 v3 那份 config 算出来的同一个）。
_MODELS = os.path.join(根, "..", "memory-lab", "models")
os.environ.setdefault("VEC_MODEL", os.path.join(_MODELS, "bge-small-zh"))
os.environ.setdefault("RERANK_MODEL", os.path.join(_MODELS, "bge-reranker"))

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
    ("换壳的时候要注意什么", {"rerank": False}),
    ("今天天气怎么样", {"rerank": False}),
]


def 装(mod_dir, name):
    sys.path.insert(0, mod_dir)
    os.chdir(mod_dir)
    return mod_dir


def main():
    侧 = sys.argv[1] if len(sys.argv) > 1 else "新"
    带 = (len(sys.argv) > 2 and sys.argv[2] == "带响铃")
    出口 = os.path.join(T, "_复核_%s%s.json" % (侧, "" if 带 else "-无铃"))

    if 侧 == "老":
        d = 装(BAK, "hybrid")
        spec = importlib.util.spec_from_file_location("hybrid", os.path.join(d, "hybrid.py"))
        mod = importlib.util.module_from_spec(spec)
        sys.modules["hybrid"] = mod
        spec.loader.exec_module(mod)
        响铃 = None
        if 带:
            import 鸣铃
            响铃 = 鸣铃.rings
    else:
        d = 装(V3, "run.共用.册.找相关")
        import run.共用.册.找相关 as mod  # noqa: N813
        响铃 = None
        if 带:
            import 鸣铃
            响铃 = 鸣铃.rings

    print("侧=", 侧, "带响铃=", 带, "模块=", getattr(mod, "__file__", "?"), flush=True)
    print("DB_INDEX=", os.environ["DB_INDEX"], "cwd=", os.getcwd(), flush=True)

    out = {}
    for i, (q, kw) in enumerate(QS, 1):
        t0 = time.time()
        这次 = dict(kw)
        if 响铃 is not None and 侧 == "新":      # 老件的 search 没有 响铃 这个口（它自己 import 鸣铃）
            这次["响铃"] = 响铃
        try:
            r = mod.search(q, **这次)
            err = None
        except Exception as e:                      # noqa: BLE001
            r, err = None, "%s: %s" % (type(e).__name__, e)
            traceback.print_exc()
        秒 = round(time.time() - t0, 1)
        out["%02d %s%s" % (i, q, "" if not kw else " --关")] = {
            "q": q, "kw": kw, "秒": 秒, "err": err, "res": r}
        print(i, q, kw, 秒, "ERR" if err else (r or {}).get("route"),
              len((r or {}).get("segs") or []),
              len((r or {}).get("跳过") or []), flush=True)

    with io.open(出口, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print("写到", 出口, flush=True)


if __name__ == "__main__":
    main()
