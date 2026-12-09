# -*- coding: utf-8 -*-
"""复审用：piece 上面那几张常量表逐值比对（AST 级）。只读。"""
import ast

留底 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前\route.py"
新 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册\时间片.py"
名 = ("RE_VAGUE", "RE_MEM_ASK", "RE_WHEN", "RE_STRETCH", "STRONG", "WEAK", "WIN_MAX",
      "_STOP_WORDS", "_NOISE")


def 取(p):
    t = ast.parse(open(p, encoding="utf-8").read())
    out = {}
    for n in t.body:
        if isinstance(n, ast.Assign):
            for tg in n.targets:
                if isinstance(tg, ast.Name):
                    out[tg.id] = ast.dump(n.value)
    return out


a, b = 取(留底), 取(新)
for k in 名:
    print("%-12s 留底有=%s 新有=%s 值同=%s" % (
        k, k in a, k in b, (a.get(k) == b.get(k)) if k in a and k in b else "—"))
