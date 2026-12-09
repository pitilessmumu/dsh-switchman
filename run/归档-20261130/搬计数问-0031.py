# -*- coding: utf-8 -*-
"""countq.py -> run\\共用\\册\\计数问.py：只改 import 与 _db 的取库路，正文逐字保留。"""
import ast
import io
import os
import sys

V3 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3")
SRC = os.path.join(V3, "countq.py")
DST = os.path.join(V3, "run", "共用", "册", "计数问.py")

src = io.open(SRC, encoding="utf-8").read()
pairs = [
    ("from run.共用.册 import 切词\n", "from . import 切词, 路径\n"),
    ("def _db():\n    # 2026-11-08：原来自己拼三层 dirname + memory-lab/index/mem.db，不认 DB_INDEX。\n"
     "    # 收进 config 一处，跟 route / db / db-build 同源。\n    import config\n    return str(config.DB)\n",
     "def _db():\n    # 2026-11-08：原来自己拼三层 dirname + memory-lab/index/mem.db，不认 DB_INDEX。\n"
     "    # 2026-11-13 搬进册：库的位置只问路径册（认 DB_INDEX），不再 import 外面那份 config。\n"
     "    return str(路径.库当前())\n"),
    ("from run.共用.册 import 推翻 as _sp\n", "from . import 推翻 as _sp\n"),
]
for old, new in pairs:
    if old not in src:
        sys.exit("找不到：%r" % old[:40])
    src = src.replace(old, new, 1)
io.open(DST, "w", encoding="utf-8", newline="\n").write(src)


def sig(path):
    tree = ast.parse(io.open(path, encoding="utf-8").read())
    out = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out[node.name] = ast.dump(node, annotate_fields=False)
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    out["=" + t.id] = ast.dump(node.value, annotate_fields=False)
    return out


a, b = sig(SRC), sig(DST)
print("只在原文:", sorted(set(a) - set(b)))
print("只在新文:", sorted(set(b) - set(a)))
print("同名不同内容:", sorted(k for k in set(a) & set(b) if a[k] != b[k]))
