# -*- coding: utf-8 -*-
"""复审用：解析作者那份 _找相关.diff（真·882 行老件 → 新册），
一、出「老 stderr 行号 → 新 _记 行号」表；二、把「不是 import / 不是 print / 不是注释文案」的可疑改动单独列出来。只读。
"""
import io
import os
import re

T = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(T, "_找相关.diff")
lines = io.open(p, encoding="utf-8").read().splitlines()

hunk = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
ol = nl = 0
stderr_old = []
记_新 = []
其余 = []
for ln in lines:
    m = hunk.match(ln)
    if m:
        ol, nl = int(m.group(1)), int(m.group(3))
        continue
    if ln.startswith(("---", "+++", "diff ")):
        continue
    if ln.startswith("-"):
        body = ln[1:].strip()
        if "file=sys.stderr" in body:
            stderr_old.append((ol, body))
        elif not (body.startswith(("import ", "from ")) or body.startswith("#") or
                  body[:1] in ('"', "'", ")") or body.startswith(("%", "（", ")"))):
            其余.append(("老", ol, body))
        ol += 1
    elif ln.startswith("+"):
        body = ln[1:].strip()
        if body.startswith("_记(跳过,"):
            记_新.append((nl, body))
        elif not (body.startswith(("import ", "from ")) or body.startswith("#") or
                  body[:1] in ('"', "'", ")", "%", "（") or body.startswith("跳过") or
                  body.startswith("res[") or body.startswith("if isinstance(res")):
            其余.append(("新", nl, body))
        nl += 1
    else:
        ol += 1
        nl += 1

print("老 stderr 语句 %d 处 / 新 _记 %d 处" % (len(stderr_old), len(记_新)))
print("| # | 老行 | 新行 | 老句（截） |")
print("|---|---|---|---|")
for i, (o, b) in enumerate(stderr_old):
    n = 记_新[i][0] if i < len(记_新) else "缺"
    print("| %d | %d | %s | %s |" % (i + 1, o, n, b[:46]))
print("\n=== 既不是 import、也不是 print、也不是注释/文案的改动（共 %d 行）===" % len(其余))
for 侧, n, b in 其余:
    print("%s %4d  %s" % (侧, n, b[:100]))
