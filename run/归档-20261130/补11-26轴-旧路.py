# -*- coding: utf-8 -*-
"""11-26 那段轴走旧路（天 起 止 会话 三栏），起止都带日期试一次。"""
import io
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
PY = r".dsh-switchman\voice\.venv\Scripts\python.exe"
RUN = r".dsh-switchman\v3\run"
MAIN = os.path.join("main", "main.py")
路 = r".dsh-switchman\axis-work\segments\2026-11-26.md"
行 = ""
for l in io.open(路, encoding="utf-8"):
    if l.startswith("- A "):
        行 = l.rstrip("\n")
        break
果 = {}
for 格 in ("做了什么", "聊了什么", "停在哪"):
    m = re.search(r"｜?%s：(.*?)(?=｜(?:做了什么|聊了什么|停在哪|用量)：|$)" % 格, 行)
    果[格] = (m.group(1).strip() if m else "")
args = [PY, MAIN, "补轴", "2026-11-26", "01:05:57", "2026-11-27 20:24:35",
        "3954db17", 果["做了什么"], 果["聊了什么"], 果["停在哪"]]
p = subprocess.run(args, cwd=RUN, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("rc=%d" % p.returncode)
print((p.stdout or "").strip()[-1200:])
if p.stderr and p.stderr.strip():
    print("--- stderr ---")
    print(p.stderr.strip()[-500:])
