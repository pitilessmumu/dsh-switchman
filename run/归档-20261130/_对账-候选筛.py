# coding: utf-8
"""对账：候选筛关 / 开两遍，拿同一套题、同一套判法算四个数。

读 分拣尺.py 落的两张 tsv（_对账-筛关.out.txt / _对账-筛开.out.txt），不查库、不调模型。
四个数：
  门开     = 该进抽屉 且 外呼「问了」
  判格准   = 门开 里 判对（判出的格在柜里且撞上真值格）
  给不出真格 = 门开 - 判对（答「都不是」/ 判到柜里已没有的旧条目 / 判到别的格）
  总分     = 每道「落点离原话几层」的档相加（同段 3 / 同页 2 / 抽屉 1 / 空 0），满分 51
"""
import ast
import os
import sys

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
            值 = ln.split("\t")
            r = dict(zip(头, 值))
            for k in ("真值格", "判出名", "判出格", "旧名无对应"):
                if r.get(k):
                    try:
                        r[k] = ast.literal_eval(r[k])
                    except Exception:
                        r[k] = []
                else:
                    r[k] = []
            r["该进抽屉"] = (r.get("该进抽屉") == "True")
            r["判对"] = (r.get("判对") == "True")
            r["档"] = int(r.get("档") or 0)
            rows.append(r)
    return rows


def 算(rows, 标签):
    应进 = [r for r in rows if r["该进抽屉"]]
    门 = [r for r in 应进 if r.get("外呼") == "问了"]
    对 = [r for r in 门 if r["判对"]]
    空 = [r for r in 门 if not r["判出格"]]
    旧 = [r for r in 门 if r["旧名无对应"]]
    别 = [r for r in 门 if r["判出格"] and not r["判对"]]
    总分 = sum(r["档"] for r in rows)
    print("%s：应进 %d｜门开 %d｜判对 %d｜给不出真格 %d（都不是 %d／旧条目 %d／别的格 %d）｜总分 %d/%d"
          % (标签, len(应进), len(门), len(对), len(门) - len(对),
             len(空), len(旧), len(别), 总分, len(rows) * 3))
    return {"门": 门, "对": 对, "空": 空, "旧": 旧, "别": 别, "总分": 总分, "应进": 应进}


关 = 读("_对账-筛关.out.txt")
开 = 读("_对账-筛开.out.txt")
关表 = {r["序"]: r for r in 关}
开表 = {r["序"]: r for r in 开}
a = 算(关, "关着筛")
b = 算(开, "开着筛")

print("\n逐道（只列判法变了的）：")
for 序 in sorted(关表):
    x, y = 关表[序], 开表[序]
    if (x.get("外呼"), x.get("判出格"), x["判对"]) == (y.get("外呼"), y.get("判出格"), y["判对"]):
        continue
    print("  %02s 关[%s %s 对=%s] → 开[%s %s 对=%s]  %s"
          % (序, x.get("外呼"), "／".join(x["判出格"]) or "空", x["判对"],
             y.get("外呼"), "／".join(y["判出格"]) or "空", y["判对"], x["q"][:30]))

挡掉 = [序 for 序 in 关表
        if (关表[序]["判出格"] and not 关表[序]["判对"])
        and not (开表[序]["判出格"] and not 开表[序]["判对"])]
print("\n关着时乱挑（判了格但不对）%d 道；开着后其中 %d 道不再乱挑（改判「都不是」或改对）"
      % (len([序 for 序 in 关表 if 关表[序]["判出格"] and not 关表[序]["判对"]]), len(挡掉)))

会 = 0
if os.path.exists(os.path.join(临, "..", "state", "分拣尺-2026-11-18.json")):
    pass
