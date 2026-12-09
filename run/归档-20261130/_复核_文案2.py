# -*- coding: utf-8 -*-
"""复审用：19 处 老print(stderr) → 新_记 文案逐字重建，只读、只打印结论。"""
import ast
import io
import os

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
老件 = os.path.join(根, "backups", "WB-手术前留底-20261112-1041", "②V3工地手术前", "hybrid.py")
新件 = os.path.join(根, "v3", "run", "共用", "册", "找相关.py")


def 读树(p):
    return ast.parse(io.open(p, encoding="utf-8").read())


def base_of(node):
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
        return node.left, node.right
    return node, None


def const_str(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


老表 = []
for n in ast.walk(读树(老件)):
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "print":
        if any(kw.arg == "file" and isinstance(kw.value, ast.Attribute) and kw.value.attr == "stderr"
               for kw in n.keywords):
            老表.append((n.lineno, n.end_lineno, n.args[0]))
新表 = []
for n in ast.walk(读树(新件)):
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "_记":
        新表.append((n.lineno, n.end_lineno, n.args[1], n.args[2]))
老表.sort()
新表.sort()

print("| # | 老行 | 新行 | 步 | 重建 |")
print("|---|---|---|---|---|")
坏 = 0
for i, (ol, oe, olit) in enumerate(老表):
    o, _op = base_of(olit)
    otext = const_str(o)
    nl, ne, n步, nlit = 新表[i]
    n, _np = base_of(nlit)
    ntext = const_str(n)
    步 = const_str(n步)
    cand = {"原样": ntext, "步+原样": (步 or "") + ntext,
            "步+跳过（）：": (步 or "") + "跳过（" + ntext + "）"}
    hit = [k for k, v in cand.items() if v == otext]
    if not hit:
        坏 += 1
    print("| %d | %d%s | %d%s | %s | %s |" % (
        i + 1, ol, "" if oe == ol else "-%d" % oe, nl, "" if ne == nl else "-%d" % ne,
        步, ("OK·" + hit[0]) if hit else "**不同**"))
    if not hit:
        print("    老:", repr(otext), "\n    新:", repr(ntext), "步=", repr(步))
print("总数 老 %d / 新 %d，不吻合 %d 处" % (len(老表), len(新表), 坏))
