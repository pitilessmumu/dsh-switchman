# -*- coding: utf-8 -*-
"""册契约机械检查：对 册\\找相关.py 做 ast 扫，贴数字（不做判断，只报数）。"""
import ast
import io
import os
import sys

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(根, "v3", "run", "共用", "册", "找相关.py")
src = io.open(p, encoding="utf-8").read()
tree = ast.parse(src)


def 名(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return ""


模块级 = [n for n in tree.body if not isinstance(n, (ast.FunctionDef, ast.ClassDef, ast.Import,
                                                     ast.ImportFrom, ast.Expr))]
顶层干活 = []
for n in 模块级:
    for sub in ast.walk(n):
        if isinstance(sub, ast.Call) and 名(sub.func) in ("connect", "open", "print", "exit",
                                                          "system", "Popen", "run", "makedirs"):
            顶层干活.append((type(sub.func).__name__, 名(sub.func), sub.lineno))

导入 = []
for n in ast.walk(tree):
    if isinstance(n, ast.Import):
        导入 += [a.name for a in n.names]
    elif isinstance(n, ast.ImportFrom):
        导入.append(("%s%s" % ("." * (n.level or 0), n.module or "")))

print("行数", src.count("\n"))
print("import config 处数", src.count("import config"))
print("from run. 处数", src.count("from run."))
print("sys.exit / sys. 处数", src.count("sys.exit"), "/", src.count("sys."))
print("print( 处数", src.count("print("), " file=sys.stderr 处数", src.count("file=sys.stderr"))
print("鸣铃 处数", src.count("鸣铃"))
print("顶层语句（非 def/import/文档串）", len(模块级))
print("顶层干活（connect/open/print/exit/system…）", len(顶层干活), 顶层干活[:5])
print("导入：", sorted(set(导入)))
print("函数：", [n.name for n in tree.body if isinstance(n, ast.FunctionDef)])
