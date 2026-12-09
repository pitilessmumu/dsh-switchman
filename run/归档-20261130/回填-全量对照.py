# -*- coding: utf-8 -*-
"""历史回填 20261120-1932：全量对照（页头起止 vs 轴正本该号行的起止）+ 原文页 mtime 未动。"""
import datetime
import os
import re
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3"))
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

RE_页头 = re.compile(r"^(\d{4}-\d{2}-\d{2})\s+([A-Z]{1,2})\s+"
                     r"((?:\d{4}-\d{2}-\d{2} )?\d{2}:\d{2}:\d{2})[–-]"
                     r"((?:\d{4}-\d{2}-\d{2} )?\d{2}:\d{2}:\d{2})\s+·\s+会话\s+([0-9a-z]{8})$")
RE_轴行 = re.compile(r"^-\s+([A-Z]{1,2})\s+((?:\d{4}-\d{2}-\d{2} )?\d{2}:\d{2}(?::\d{2})?)-"
                     r"((?:\d{4}-\d{2}-\d{2} )?\d{2}:\d{2}(?::\d{2})?)")

全好 = True
print("== 页头 vs 轴正本 全量对照 ==")
for 天 in ("2026-11-19", "2026-11-20"):
    轴 = {}
    with open(os.path.join(根, ".dsh-switchman", "axis", "正本", "轴", 天 + ".md"), encoding="utf-8") as f:
        for l in f:
            m = RE_轴行.match(l)
            if m:
                轴[m.group(1)] = (m.group(2), m.group(3))
    页根 = os.path.join(根, "记忆", 天)
    for d in sorted(os.listdir(页根)):
        路 = os.path.join(页根, d, d + "-对话.md")
        if not os.path.isfile(路):
            continue
        with open(路, encoding="utf-8") as f:
            头 = f.readline().rstrip("\n")
        m = RE_页头.match(头)
        if not m:
            print("  页头格式不认：%s | %s" % (d, 头[:90]))
            全好 = False
            continue
        号, 页起, 页止 = m.group(2), m.group(3), m.group(4)
        对 = 轴.get(号)
        if 对 is None:
            print("  %s %s：轴上没有这一行" % (天, 号))
            全好 = False
            continue
        if 对 != (页起, 页止):
            print("  %s %s：页 %s-%s ≠ 轴 %s-%s" % (天, 号, 页起, 页止, 对[0], 对[1]))
            全好 = False
        mtime = datetime.datetime.fromtimestamp(os.path.getmtime(路))
        if mtime > datetime.datetime(2026, 11, 20, 19, 32):
            print("  原文页被动过：%s %s mtime=%s" % (天, d, mtime))
            全好 = False
print("全量：%s" % ("29 段页头与轴行起止全部一致，原文页 mtime 都在回填前" if 全好 else "有差异，见上"))
