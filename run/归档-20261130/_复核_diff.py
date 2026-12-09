# -*- coding: utf-8 -*-
"""复审用：老件 vs 新册 逐函数 diff + stderr→跳过 映射，只读，落盘到 tools\\_复核_diff.txt。"""
import ast
import difflib
import io
import os

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
老件 = os.path.join(根, "backups", "WB-手术前留底-20261112-1041", "②V3工地手术前", "hybrid.py")
新件 = os.path.join(根, "v3", "run", "共用", "册", "找相关.py")
出口 = os.path.join(根, "tools", "_复核_diff.txt")

def 读(p):
    with io.open(p, encoding="utf-8") as f:
        return f.read().splitlines()

old = 读(老件)
new = 读(新件)

def 段(lines, tree):
    out = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out[node.name] = (node.lineno, node.end_lineno)
    return out

so, sn = 段(old, ast.parse("\n".join(old))), 段(new, ast.parse("\n".join(new)))

buf = []
buf.append("老件行数 %d, 新件行数 %d" % (len(old), len(new)))
buf.append("老件顶层函数 %s" % sorted(so))
buf.append("新件顶层函数 %s" % sorted(sn))
buf.append("只老有 %s" % sorted(set(so) - set(sn)))
buf.append("只新有 %s" % sorted(set(sn) - set(so)))
buf.append("")

for name in sorted(set(so) & set(sn), key=lambda n: so[n][0]):
    a, b = so[name], sn[name]
    la = old[a[0] - 1:a[1]]
    lb = new[b[0] - 1:b[1]]
    d = list(difflib.unified_diff(la, lb, fromfile="old:%s@%d-%d" % (name, a[0], a[1]),
                                  tofile="new:%s@%d-%d" % (name, b[0], b[1]), lineterm="", n=1))
    buf.append("=" * 70)
    buf.append("%s  老 %d-%d (%d 行) / 新 %d-%d (%d 行)  差异行 %d"
               % (name, a[0], a[1], len(la), b[0], b[1], len(lb), len(d)))
    buf.extend(d)

# 顶层非函数/类的语句（常量、docstring、import）也 diff 一下
def 非函数(lines, tree):
    keep = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        for i in range(node.lineno, (node.end_lineno or node.lineno) + 1):
            keep.append(lines[i - 1])
    return keep

d = list(difflib.unified_diff(非函数(old, ast.parse("\n".join(old))), 非函数(new, ast.parse("\n".join(new))),
                              fromfile="old:top", tofile="new:top", lineterm="", n=1))
buf.append("=" * 70)
buf.append("顶层非函数语句 diff 行数 %d" % len(d))
buf.extend(d)

# stderr 映射：老 print(...,file=sys.stderr) 每处，找新件里最近的下一个 _记
old_err, new记 = [], []
for i, line in enumerate(old, 1):
    if "file=sys.stderr" in line:
        old_err.append(i)
for i, line in enumerate(new, 1):
    if "_记(跳过," in line:
        new记.append(i)
buf.append("=" * 70)
buf.append("老 stderr 语句 %d 处: %s" % (len(old_err), old_err))
buf.append("新 _记 调用 %d 处: %s" % (len(new记), new记))

io.open(出口, "w", encoding="utf-8", newline="\n").write("\n".join(buf))
print("写到", 出口, "行数", len(buf))
