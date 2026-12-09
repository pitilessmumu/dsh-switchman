# -*- coding: utf-8 -*-
"""11-26 那根：先把箱里当年那行错轴的影子清掉（玻璃里还留着证据），再把正行补上。"""
import importlib
import io
import os
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
for p in (r".dsh-switchman\v3", r".dsh-switchman\v3\run"):
    if p not in sys.path:
        sys.path.insert(0, p)
箱 = importlib.import_module("模块.写轴.内部.箱")
根 = os.path.abspath(".")

print("== 清之前箱里有什么")
try:
    print(" ", 箱.查(根, "2026-11-26", "A"))
except Exception as e:
    print("  查炸:", type(e).__name__, e)
print("== 清箱")
try:
    print("  删了:", 箱.清箱(根, "2026-11-26", "A"))
except Exception as e:
    print("  清箱炸:", type(e).__name__, e)
print("== 清之后")
try:
    print(" ", 箱.查(根, "2026-11-26", "A"))
except Exception as e:
    print("  查炸:", type(e).__name__, e)

路 = r".dsh-switchman\axis-work\segments\2026-11-26.md"
行 = ""
for l in io.open(路, encoding="utf-8"):
    if l.startswith("- A "):
        行 = l.rstrip("\n")
        break
三 = {}
for 格 in ("做了什么", "聊了什么", "停在哪"):
    m = re.search(r"｜?%s：(.*?)(?=｜(?:做了什么|聊了什么|停在哪|用量)：|$)" % 格, 行)
    三[格] = (m.group(1).strip() if m else "")
print("== 三栏 %d/%d/%d 字" % (len(三["做了什么"]), len(三["聊了什么"]), len(三["停在哪"])))

PY = r".dsh-switchman\voice\.venv\Scripts\python.exe"
args = [PY, os.path.join("main", "main.py"), "补轴", "2026-11-26",
        "01:05:57", "2026-11-27 20:24:35", "3954db17",
        三["做了什么"], 三["聊了什么"], 三["停在哪"]]
p = subprocess.run(args, cwd=r".dsh-switchman\v3\run", capture_output=True, text=True,
                   encoding="utf-8", errors="replace")
print("== 补轴 rc=%d" % p.returncode)
print((p.stdout or "").strip()[-1200:])
if p.stderr and p.stderr.strip():
    print("--- stderr ---")
    print(p.stderr.strip()[-500:])
