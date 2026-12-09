# -*- coding: utf-8 -*-
"""复审用：册契约静态扫描——找相关.py 里的 import config / from run. / print( / sys.exit /
顶层 connect·open·读文件；外加登记名字条数。只读。"""
import ast
import io
import os
import re

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V3 = os.path.join(根, "v3")
目标 = os.path.join(V3, "run", "共用", "册", "找相关.py")
src = io.open(目标, encoding="utf-8").read()
tree = ast.parse(src)

import_config = []
from_run = []
prints = []
sys_exit = []
顶层调用 = []

for n in ast.walk(tree):
    if isinstance(n, ast.Import):
        for a in n.names:
            if a.name.split(".")[0] == "config":
                import_config.append(n.lineno)
    elif isinstance(n, ast.ImportFrom):
        mod = n.module or ""
        if mod.split(".")[0] == "config":
            import_config.append(n.lineno)
        if mod.startswith("run") or (n.level == 0 and mod.startswith("run")):
            from_run.append((n.lineno, mod))
    elif isinstance(n, ast.Call):
        f = n.func
        名 = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else "")
        if 名 == "print":
            prints.append(n.lineno)
        if 名 == "exit" and isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id == "sys":
            sys_exit.append(n.lineno)

for node in tree.body:
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom)):
        continue
    for sub in ast.walk(node):
        if isinstance(sub, ast.Call):
            f = sub.func
            名 = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else "")
            if 名 in ("connect", "open", "load", "read", "readlines", "read_text", "executemany", "execute"):
                顶层调用.append((sub.lineno, 名))

print("文件", 目标, "总行", len(src.splitlines()))
print("import config（含 from config import）:", len(import_config), import_config)
print("from run. 开头:", len(from_run), from_run)
print("print( 调用:", len(prints), prints)
print("sys.exit 调用:", len(sys_exit), sys_exit)
print("顶层 connect/open/读 调用:", len(顶层调用), 顶层调用)

# 顶层裸 calling（模块体里除 import/def/class/赋值/常量外的表达式）
裸 = []
for node in tree.body:
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom,
                         ast.Assign, ast.AnnAssign, ast.Expr)):
        if isinstance(node, ast.Expr):
            if isinstance(node.value, (ast.Constant, ast.Str)):
                continue
            裸.append((node.lineno, ast.dump(node.value)[:80]))
        continue
    裸.append((node.lineno, type(node).__name__))
print("顶层非声明语句:", 裸)

# 顶层 import 的模块名一览
tops = []
for node in tree.body:
    if isinstance(node, ast.Import):
        tops.append(", ".join(a.name for a in node.names))
    elif isinstance(node, ast.ImportFrom):
        tops.append("%s%s import %s" % ("." * node.level, node.module or "",
                                      ", ".join(a.name for a in node.names)))
print("顶层 import:", tops)

# 登记名字条数
init = io.open(os.path.join(V3, "run", "共用", "__init__.py"), encoding="utf-8").read()
print("注册.记( 行数:", len(re.findall(r"注册\.记\(", init)),
      "| 其中 记位置:", len(re.findall(r"注册\.记位置\(", init)))
try:
    import subprocess
    out = subprocess.run(["git", "-C", V3, "status", "--porcelain", "--", "run/共用/册/找相关.py"],
                         capture_output=True, text=True, encoding="utf-8")
    print("git status:", out.stdout.strip() or "(册不在版本控制里)")
except Exception as e:
    print("git 查不了:", e)
