# coding: utf-8
"""量 _认抄行 的认法分布：真数据、干跑（副本上跑），一个字节不写写真盘。

用法（工作区根下，voice 那个解释器）：
  $env:PYTHONPATH='.dsh-switchman\\v3\\run;.dsh-switchman\\v3'
  python .dsh-switchman\\run\\量-认抄行-20261130.py 2026-11-25 2026-11-29

问的是这一件事：真语料里那些轴行，有多少是靠「起秒精确」这一步认回来的、
多少是靠号认的、多少落到 ±容差＋判配对那档、又有多少认不到。
"""
import collections
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")

根 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(根, r".dsh-switchman\v3\run"))
sys.path.insert(0, os.path.join(根, r".dsh-switchman\v3"))

from 模块 import 写轴  # noqa: E402

天们 = sys.argv[1:] or ["2026-11-25", "2026-11-26", "2026-11-27", "2026-11-28", "2026-11-29"]

_原 = 写轴._认抄行
计 = collections.Counter()
细 = []
_当前天 = [""]


def _归类(法):
    if 法.startswith("页头号"):
        return "页头号"
    if 法.startswith("段号"):
        return "段号"
    if 法.startswith("起秒"):
        return "起秒"
    if 法.startswith("±"):
        return "容差·判配对"
    return "认不到"


def _包(轴行, 起秒, 会话, 段号="", 页头号="", 止秒=None, 天=None):
    i, 旧, 法 = _原(轴行, 起秒, 会话, 段号, 页头号, 止秒=止秒, 天=天)
    类 = _归类(法)
    计[类] += 1
    if 类 == "认不到":
        细.append({"天": _当前天[0], "起秒": int(起秒), "会话": 会话, "段号": 段号,
                   "页头号": 页头号, "止秒": 止秒, "说法": 法})
    elif 类 in ("起秒", "容差·判配对", "段号") and ("（" in 法 or "±" in 法):
        细.append({"天": _当前天[0], "起秒": int(起秒), "会话": 会话, "段号": 段号,
                   "页头号": 页头号, "止秒": 止秒, "说法": 法})
    return i, 旧, 法


写轴._认抄行 = _包

每天 = {}
for 天 in 天们:
    _当前天[0] = 天
    try:
        r = 写轴.轴认页(天, 干跑=True)
    except Exception as e:  # noqa: BLE001
        print("%s 干跑抛了：%s" % (天, e))
        continue
    每天[天] = {"行数": r.get("行数"), "做": len(r.get("做") or []),
                "抄了": r.get("抄了"), "跳过": r.get("跳过"),
                "话条数": len(r.get("话") or []), "干跑": r.get("干跑")}
    print("%s 轴行 %s / 做 %d / 抄了 %s / 跳过 %s / 话 %d"
          % (天, r.get("行数"), len(r.get("做") or []), r.get("抄了"),
             r.get("跳过"), len(r.get("话") or [])))

合计 = sum(计.values())
print("-" * 44)
for 名, n in 计.most_common():
    print("%-8s %5d  %.1f%%" % (名, n, 100.0 * n / 合计 if 合计 else 0))
print("合计 %d 次认行" % 合计)

态 = os.path.join(根, r".dsh-switchman\state")
os.makedirs(态, exist_ok=True)
出路 = os.path.join(态, "认抄行-量-20261130.json")
with open(出路, "w", encoding="utf-8") as f:
    json.dump({"天们": 天们, "每天": 每天, "计数": dict(计), "细": 细},
              f, ensure_ascii=False, indent=1)
print("细账：" + 出路)
