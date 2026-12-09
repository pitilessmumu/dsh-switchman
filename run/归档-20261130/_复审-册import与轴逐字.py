# -*- coding: utf-8 -*-
"""复审用：册目录「非标准库绝对 import」全景 + 轴窗/轴标 函数体逐字比对。只读。"""
import ast
import os
import sys

册 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册"
白 = set(sys.stdlib_module_names) | {"numpy"}
找 = {}
for fn in sorted(os.listdir(册)):
    if not fn.endswith(".py"):
        continue
    t = ast.parse(open(os.path.join(册, fn), encoding="utf-8").read())
    for n in ast.walk(t):
        名 = None
        if isinstance(n, ast.Import):
            for a in n.names:
                名 = a.name.split(".")[0]
                找.setdefault(fn, set()).add(("绝对", 名, n.lineno))
        elif isinstance(n, ast.ImportFrom) and not n.level:
            名 = (n.module or "").split(".")[0]
            找.setdefault(fn, set()).add(("绝对", 名, n.lineno))
坏 = []
for fn, s in 找.items():
    for 样, 名, ln in sorted(s, key=lambda x: x[2]):
        if 名 in 白 or 名 == "run":
            continue
        坏.append("%s:%d 绝对 import %s" % (fn, ln, 名))
print("册里非标准库/非 run.* 的绝对 import：%d 处" % len(坏))
for x in 坏:
    print("  " + x)

# 轴窗/轴标 函数体逐字比对（留底 axis.py 只换了 db 的取法）
根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前\axis.py"
现 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册"


def 函数(src, names):
    t = ast.parse(src)
    out = {}
    for n in t.body:
        if isinstance(n, ast.FunctionDef) and n.name in names:
            out[n.name] = ast.get_source_segment(src, n)
    return out


老 = open(根, encoding="utf-8").read()
新窗 = open(os.path.join(现, "轴窗.py"), encoding="utf-8").read()
新标 = open(os.path.join(现, "轴标.py"), encoding="utf-8").read()
A = 函数(老, {"lane_on", "rows", "window", "_min", "tag"})
B = dict(函数(新窗, {"lane_on", "rows", "window", "_min"}))
B.update(函数(新标, {"tag"}))
for k in ("lane_on", "rows", "window", "_min", "tag"):
    a = A[k].replace("import db as dbmod\n", "").replace("dbmod.connect()", "存储.connect()")
    b = B[k]
    print("%-8s 逐字同=%s（老 %d 字 / 新 %d 字）" % (k, a == b, len(a), len(b)))
    if a != b:
        import difflib
        for x in difflib.unified_diff(a.splitlines(), b.splitlines(), "留底", "新册", lineterm="", n=0):
            print("   " + x)
