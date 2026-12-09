# coding: utf-8
"""搬完自证：老 route.py 对新 route.py 对新 册\\定位.py，按 FunctionDef / Assign 的 dump 比。

三类结论：只在原文 / 只在新文 / 同名不同内容（不同内容的那几个再把源码逐行 diff 出来，
让人一眼看出差的只是 import 和取路径那几行）。
"""
import ast
import difflib
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
V3 = os.path.join(W, ".dsh-switchman", "v3")
BK = r"E:\家里备份\backups\v3-定位-20261113"
旧_p = os.path.join(BK, "route.py")
新R_p = os.path.join(V3, "route.py")
册_p = os.path.join(V3, "run", "共用", "册", "定位.py")


def 读(p):
    return io.open(p, encoding="utf-8").read()


def 收(src):
    """{名字: (dump, 源码片区)}，只看顶层 FunctionDef / Assign。"""
    t = ast.parse(src)
    行们 = src.splitlines(True)
    out = {}
    for n in t.body:
        名 = None
        if isinstance(n, ast.FunctionDef):
            名 = n.name
        elif isinstance(n, ast.Assign):
            目标 = [x.id for x in n.targets if isinstance(x, ast.Name)]
            if 目标:
                名 = 目标[0]
        if 名:
            out[名] = (ast.dump(n), "".join(行们[n.lineno - 1:n.end_lineno]))
    return out


def 比(旧, 新, 标题):
    print("\n=== %s ===" % 标题)
    只原 = sorted(set(旧) - set(新))
    只新 = sorted(set(新) - set(旧))
    同名 = sorted(set(旧) & set(新))
    同 = [k for k in 同名 if 旧[k][0] == 新[k][0]]
    异 = [k for k in 同名 if 旧[k][0] != 新[k][0]]
    print("只在原文（%d）：%s" % (len(只原), "、".join(只原) or "无"))
    print("只在新文（%d）：%s" % (len(只新), "、".join(只新) or "无"))
    print("同名同内容（%d）：%s" % (len(同), "、".join(同) or "无"))
    print("同名不同内容（%d）：%s" % (len(异), "、".join(异) or "无"))
    for k in 异:
        print("  --- %s 的源码差异 ---" % k)
        d = difflib.unified_diff(旧[k][1].splitlines(), 新[k][1].splitlines(),
                                 "旧/%s" % k, "新/%s" % k, lineterm="", n=0)
        for 线 in list(d)[2:]:
            print("  " + 线)


旧R = 收(读(旧_p))
新R = 收(读(新R_p))
新册 = 收(读(册_p))
比(旧R, 新册, "老 route.py → 新 册/定位.py")
比(旧R, 新R, "老 route.py → 新 route.py")
