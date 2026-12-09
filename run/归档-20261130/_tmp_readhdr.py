# -*- coding: utf-8 -*-
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
base = r"记忆\2026-11-21"
dirs = ["22.02-07.00","07.00-08.21","08.21-08.37","08.37-09.29","09.30-11.13","11.16-12.14","12.14-12.44"]
for d in dirs:
    for k in ["对话","思考","接力"]:
        p = f"{base}\\{d}\\{d}-{k}.md"
        with open(p, encoding="utf-8") as f:
            print(d, "|", k, "|", f.readline().rstrip("\n"))
