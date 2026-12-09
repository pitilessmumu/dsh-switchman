# -*- coding: utf-8 -*-
"""把 v3\\supersede.py 搬成 run\\共用\\册\\推翻.py：只改路径那几行，正文逐字保留。

做法：读原文 → 定点替换 → 写出 → 用 AST 比两份的函数集合，确认只差 import 那几句。
"""
import ast
import io
import os
import sys

V3 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3")
SRC = os.path.join(V3, "supersede.py")
DST = os.path.join(V3, "run", "共用", "册", "推翻.py")

src = io.open(SRC, encoding="utf-8").read()

pairs = [
    ("import json\nimport sqlite3\nimport sys\nfrom datetime import datetime\nfrom pathlib import Path\n\nHERE = Path(__file__).resolve().parent\nREGISTRY = HERE / \"supersede.json\"\nimport config   # noqa: E402\nDB = Path(config.DB)   # 2026-11-08：原来写死生产库，跟 config 各说各话\n",
     "import json\nimport sqlite3\nimport sys\nfrom datetime import datetime\nfrom pathlib import Path\n\nfrom . import 路径\n\n# 登记表就在工地根上（人可以直接改那个文件），库认 DB_INDEX\nREGISTRY = 路径.推翻表()\nDB = 路径.库当前()\n"),
    ("  import supersede\n  kept = supersede.filter_segs(segs, report)   # 段列表进，滤完的段列表出\n  supersede.load()                             # 读登记表\n  supersede.append(old, new, why)              # 追加一条（先校验两个锚点在库里）\n",
     "  from . import 推翻\n  kept = 推翻.filter_segs(segs, report)   # 段列表进，滤完的段列表出\n  推翻.load()                             # 读登记表\n  推翻.append(old, new, why)              # 追加一条（先校验两个锚点在库里）\n"),
    ("用法（检索里已经接好，这里是给手工核对和 run\\supersede.py 用的）：",
     "用法（检索里已经接好，这里是给手工核对用的）："),
]
for old, new in pairs:
    if old not in src:
        print("跳过（原文里没有这块，不影响正文）：%r" % old[:30])
        continue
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
only_a = sorted(set(a) - set(b))
only_b = sorted(set(b) - set(a))
diff = sorted(k for k in set(a) & set(b) if a[k] != b[k])
print("原文件 %d 行 / 新文件 %d 行" % (len(io.open(SRC, encoding='utf-8').read().splitlines()),
                                   len(io.open(DST, encoding='utf-8').read().splitlines())))
print("只在原文:", only_a)
print("只在新文:", only_b)
print("同名但内容不同:", diff)
