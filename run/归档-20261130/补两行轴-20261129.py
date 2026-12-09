# -*- coding: utf-8 -*-
"""走补轴正门补两行迟到的轴：11-26 的 A 段、11-27 的 B 段。
三栏直接用当年草稿里的原文（那是当时写下来的，不是我现在的转述），起止改用段表的真段界。"""
import io
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
PY = r".dsh-switchman\voice\.venv\Scripts\python.exe"
RUN = r".dsh-switchman\v3\run"
MAIN = os.path.join("main", "main.py")
SEG = r".dsh-switchman\axis-work\segments"


def 三栏(路, 号):
    行 = ""
    for l in io.open(路, encoding="utf-8"):
        if l.startswith("- %s " % 号):
            行 = l.rstrip("\n")
            break
    if not 行:
        raise SystemExit("草稿里没有 %s 那一行：%s" % (号, 路))
    果 = {}
    for 格 in ("做了什么", "聊了什么", "停在哪"):
        m = re.search(r"｜?%s：(.*?)(?=｜(?:做了什么|聊了什么|停在哪|用量)：|$)" % 格, 行)
        果[格] = (m.group(1).strip() if m else "")
    return 果


def 补(天, 起, 止, 会, 三):
    args = [PY, MAIN, "补轴", 天, 起, 止, 会,
            三["做了什么"], 三["聊了什么"], 三["停在哪"]]
    p = subprocess.run(args, cwd=RUN, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    print("== 补轴 %s %s→%s rc=%d" % (天, 起, 止, p.returncode))
    out = (p.stdout or "").strip()
    print(out[-1200:] if out else "（没输出）")
    if p.stderr and p.stderr.strip():
        print("--- stderr ---")
        print(p.stderr.strip()[-800:])


甲 = 三栏(os.path.join(SEG, "2026-11-26.md"), "A")
print("11-26 三栏取了：做了什么 %d 字 / 聊了什么 %d 字 / 停在哪 %d 字"
      % (len(甲["做了什么"]), len(甲["聊了什么"]), len(甲["停在哪"])))
补("2026-11-26", "01:05:57", "2026-11-27 20:24:35", "3954db17", 甲)

乙 = 三栏(os.path.join(SEG, "2026-11-27.md"), "B")
print("11-27 三栏取了：做了什么 %d 字 / 聊了什么 %d 字 / 停在哪 %d 字"
      % (len(乙["做了什么"]), len(乙["聊了什么"]), len(乙["停在哪"])))
补("2026-11-27", "20:24:35", "22:03:56", "3954db17", 乙)
