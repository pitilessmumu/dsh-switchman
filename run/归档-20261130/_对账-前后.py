# coding: utf-8
"""把改前、改后两张对账表拉到一起，用同一把尺子重新算「落点离原话多远」。

为什么必须重算：改后那张表打印的「档」用的是 层=3 那把尺子，可抽屉交出来的落点
是「格锚点」（ac000005-xxx）不是原话段——量具._档 的规矩是「抽屉那层给 1」（隔一层的
结论也算指对）。拿层 3 去量抽屉的落点，等于把抽屉的功劳全判成 0。
所以两张表都按同一条规矩重算：生产 route=格定位 → 层 1，其余 → 层 3。

只读两张 tsv，不调模型、不查库。
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 模块 import 量具  # noqa: E402

临 = os.path.dirname(os.path.abspath(__file__))
锚表 = 量具._锚表()


def 读(名):
    p = os.path.join(临, 名)
    行们 = []
    with open(p, encoding="utf-8") as f:
        头 = f.readline().rstrip("\n").split("\t")
        for ln in f:
            ln = ln.rstrip("\n")
            if not ln or ln.startswith("== 反向 =="):
                break
            值 = ln.split("\t")
            行们.append(dict(zip(头, 值)))
    return 行们


def 档(行):
    落 = 行.get("落点") or "-"
    if 落 == "-":
        return 0
    层 = 1 if (行.get("生产") or "") == "格定位" else 3
    return 量具._档(落, 行.get("锚"), 锚表, 层)


前 = 读("_分拣对账.txt")
后 = 读("_分拣对账-改后.txt")
前表 = {r["q"]: r for r in 前}
后表 = {r["q"]: r for r in 后}

print("%-30s %-4s %-4s %-10s %-10s %s" % ("题", "前", "后", "生产前", "生产后", "改"))
print("-" * 96)
合前 = 合后 = 0
变好 = 变坏 = 0
for q, b in 前表.items():
    a = 后表.get(q)
    if not a:
        continue
    d1, d2 = 档(b), 档(a)
    合前 += d1
    合后 += d2
    标 = ""
    if d2 > d1:
        标 = "↑"
        变好 += 1
    elif d2 < d1:
        标 = "↓"
        变坏 += 1
    print("%-30s %-4s %-4s %-10s %-10s %s" % (
        q[:30], d1, d2, (b.get("生产") or "")[:10], (a.get("生产") or "")[:10], 标))

print("-" * 96)
print("同段3/同页2/抽屉1 加权总分：改前 %d → 改后 %d（满分 %d）" % (合前, 合后, len(前表) * 3))
print("变好 %d 道，变坏 %d 道" % (变好, 变坏))
门没开前 = [r for r in 前 if "门没开" in (r.get("判定") or "")]
print("改前门没开 %d 道；改后门没开 %d 道"
      % (len(门没开前), len([r for r in 后 if r.get("外呼") == "没问"])))
print("改后认格没问到 %d 道" % len([r for r in 后 if r.get("外呼") == "没问到"]))
