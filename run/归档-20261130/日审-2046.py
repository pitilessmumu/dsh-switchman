# -*- coding: utf-8 -*-
"""日审素材 v2：按架各挑一根没审过的，摆格名 + 轴正文。只读不写。"""
import io
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, ".dsh-switchman", "v3"))
import 抽屉  # noqa: E402

柜 = 抽屉.读(抽屉.柜路径())
针 = 柜["针"]
名 = {(g["x"], g["y"]): g.get("名", "?") for g in 柜["格"]}

已审 = {"00:22-02:12", "06:37-06:46", "20:15-21:18"}  # 11-11 01:49 审过的那三根

选 = []
for 架号 in (1, 2, 3):
    候选 = [k for k in 针
            if any(x == 架号 for x, y in k["格"]) and k["段"] not in 已审]
    for k in reversed(候选):
        if all(k["段"] != s["段"] for s in 选):
            选.append(k)
            break

for k in 选:
    天, 段 = k["天"], k["段"]
    print("=" * 58)
    print("天 %s 段 %s 提交版本 %s" % (天, 段, k.get("版本")))
    for x, y in k["格"]:
        print("  挂 %d.%d —— %s" % (x, y, 名.get((x, y), "?")))
    轴p = os.path.join(ROOT, "记忆", "轴", "%s.md" % 天)
    if not os.path.exists(轴p):
        print("  ⚠ 轴文件不在：%s" % 轴p)
        continue
    找 = None
    for 行 in io.open(轴p, encoding="utf-8").read().splitlines():
        s = 行.strip()
        if s.startswith("- ") and 段 in s:
            找 = s
            break
    print("  正文：%s" % ((找 or "⚠ 轴正文里没找到这一段")[:320]))
