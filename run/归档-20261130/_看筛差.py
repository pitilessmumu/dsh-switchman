# coding: utf-8
"""看两遍差在哪：每道的判出格、档，以及「关着时判的那个格在不在开着的候选里」。

只读两张 tsv + 本地筛（不调模型）。用来回答「筛子到底挡掉了哪些乱挑」。
"""
import ast
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 共用.册 import 定位, 咀嚼  # noqa: E402

临 = os.path.dirname(os.path.abspath(__file__))


def 读(名):
    p = os.path.join(临, 名)
    rows = []
    with open(p, encoding="utf-8") as f:
        头 = f.readline().rstrip("\n").split("\t")
        for ln in f:
            ln = ln.rstrip("\n")
            if not ln:
                continue
            r = dict(zip(头, ln.split("\t")))
            for k in ("判出格", "真值格"):
                try:
                    r[k] = ast.literal_eval(r[k]) if r.get(k) else []
                except Exception:
                    r[k] = []
            r["档"] = int(r.get("档") or 0)
            rows.append(r)
    return rows


关 = {r["q"]: r for r in 读("_对账-筛关.out.txt")}
开 = {r["q"]: r for r in 读("_对账-筛开.out.txt")}

print("序  关判出(档) → 开判出(档)  关的判出在开候选里吗")
不在 = 0
for i, q in enumerate(关, 1):
    a, b = 关[q], 开.get(q) or {}
    候选 = [c["head"] for c in 定位.筛候选(q, 嚼过=咀嚼.嚼(q))]
    在 = [x in 候选 for x in (a.get("判出格") or [])]
    不在 += 1 if (a.get("判出格") and not all(在)) else 0
    print("%02d  %-18s(%d) → %-18s(%d)  %s 候选=%s"
          % (i, "／".join(a.get("判出格") or []) or ("没问到" if a.get("外呼") != "问了" else "空"),
             a["档"],
             "／".join(b.get("判出格") or []) or ("没问到" if b.get("外呼") != "问了" else "空"),
             b.get("档", 0),
             "不在" if (a.get("判出格") and not all(在)) else "-",
             "／".join(候选[:3])))

print("\n关着时判了格、但那个格不在开着的候选里的：%d 道" % 不在)
print("关总分 %d → 开总分 %d"
      % (sum(r["档"] for r in 关.values()), sum((开.get(q) or {}).get("档", 0) for q in 关)))
