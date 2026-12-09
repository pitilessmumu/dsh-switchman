# coding: utf-8
"""把三跑（不筛／仅剔死／全量筛）的 tsv 摆到一起，出六个格子、第 8 题、没回来的题号、死名单。"""
import ast
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
临 = os.path.dirname(os.path.abspath(__file__))


def 读(标签):
    p = os.path.join(临, "_三跑-%s.out.txt" % 标签)
    if not os.path.exists(p):
        return None
    rows = []
    with open(p, encoding="utf-8") as f:
        头 = f.readline().rstrip("\n").split("\t")
        for ln in f:
            ln = ln.rstrip("\n")
            if not ln:
                continue
            rows.append(dict(zip(头, ln.split("\t"))))
    for r in rows:
        for k in ("真值格", "判出格", "判出名", "旧名无对应"):
            try:
                r[k] = ast.literal_eval(r[k]) if r.get(k) else []
            except Exception:
                r[k] = []
        r["该进抽屉"] = r["该进抽屉"] == "True"
        r["判对"] = r["判对"] == "True"
        r["档"] = int(r["档"] or 0)
    return rows


def 算(行们):
    应 = [r for r in 行们 if r["该进抽屉"]]
    门 = [r for r in 应 if r["外呼"] == "问了"]
    对 = [r for r in 门 if r["判对"]]
    return {"应": len(应), "门": len(门), "对": len(对), "给不出": len(门) - len(对),
            "总分": sum(r["档"] for r in 行们)}

标签们 = ["不筛", "仅剔死", "全量筛"]
表 = {t: 读(t) for t in 标签们}
print("跑\t门开\t判对\t给不出柜里格\t总分")
for t in 标签们:
    if 表[t] is None:
        print("%s\t（没有表）" % t)
        continue
    s = 算(表[t])
    print("%s\t%d/%d\t%d\t%d\t%d" % (t, s["门"], s["应"], s["对"], s["给不出"], s["总分"]))

print("\n第 8 题（记忆里哪几份是不能忘的）：")
for t in 标签们:
    if not 表[t]:
        continue
    r = next((x for x in 表[t] if x["序"] == "8"), None)
    if r:
        print("  %-5s 外呼=%s 候选=%s 判出=%s 真值=%s 判对=%s 档=%d"
              % (t, r["外呼"], r.get("候选数", "?"), "／".join(r["判出格"]) or "空",
                 "／".join(sorted(r["真值格"])), "是" if r["判对"] else "否", r["档"]))

print("\n没回来（外呼≠问了）的题号：")
for t in 标签们:
    if not 表[t]:
        continue
    缺 = [x["序"] for x in 表[t] if x["该进抽屉"] and x["外呼"] != "问了"]
    print("  %-5s %s" % (t, "、".join(缺) or "无"))

print("\n逐道判出（三跑并排）：")
print("序  不筛[外呼/判出]                          仅剔死[外呼/判出]                    全量筛[外呼/判出]")
for i in range(1, 18):
    cells = []
    for t in 标签们:
        if not 表[t]:
            cells.append("-")
            continue
        r = next((x for x in 表[t] if x["序"] == str(i)), None)
        cells.append("%s|%s" % (r["外呼"][:6], "／".join(r["判出格"]) or "空") if r else "-")
    print("%02d  %-42s %-42s %s" % (i, cells[0], cells[1], cells[2]))

p = os.path.join(os.path.dirname(临), "state", "分拣尺-2026-11-18.json")
if os.path.exists(p):
    d = json.load(open(p, encoding="utf-8"))
    print("\n死名单（state 名单.映射 处置=历史）：")
    for x in d["名单"]["映射"]:
        if x["处置"] == "历史":
            print("  %s（%s，把握：%s%s）" % (x["原"], x["anchor"], x["把握"],
                                          "，存疑：" + x["存疑"] if x.get("存疑") else ""))
