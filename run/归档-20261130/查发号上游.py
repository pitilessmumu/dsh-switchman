# coding: utf-8
"""查写轴八处发号的落脚：每一处在哪个函数里、这一行到底调了谁、那个函数还有谁在调。

只读，不改任何东西。给「写轴内部八处发号还没接到排号口」这一条做侦察：
先分清哪些站在活路上（有人调）、哪些是给已作废程序留的死口子（没人调）。
"""
import ast
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

根 = os.path.join(".dsh-switchman", "v3", "run", "模块", "写轴")
搜索根 = [os.path.join(".dsh-switchman", "v3")]
目标 = {"轴本体.py": [1101, 1947, 1955, 1996, 2597], "__init__.py": [987, 1997, 2828]}


def 函数表(源):
    """返回 [(起行, 止行, 全名, 简单名)]，含嵌套。"""
    树 = ast.parse(源)
    出 = []

    def 走(结, 前缀):
        for 子 in ast.iter_child_nodes(结):
            if isinstance(子, ast.FunctionDef):
                名 = 前缀 + 子.name if not 前缀 else 前缀 + "." + 子.name
                出.append((子.lineno, getattr(子, "end_lineno", 子.lineno), 名, 子.name))
                走(子, 名)

    走(树, "")
    return 出


def 找所在(表, 行):
    内 = None
    for 起, 止, 全, 简 in 表:
        if 起 <= 行 <= 止 and (内 is None or 起 >= 内[0]):
            内 = (起, 止, 全, 简)
    return 内


def 搜调用(名):
    中 = []
    for 底 in 搜索根:
        for 处, _, 名们 in os.walk(底):
            for f in 名们:
                if not f.endswith(".py"):
                    continue
                路 = os.path.join(处, f)
                try:
                    行们 = io.open(路, encoding="utf-8", errors="replace").read().splitlines()
                except OSError:
                    continue
                for i, t in enumerate(行们, 1):
                    if re.search(re.escape(名) + r"\s*\(", t) and not re.match(r"\s*def\s+" + re.escape(名), t):
                        中.append("%s:%d: %s" % (路, i, t.strip()[:110]))
    return 中


for 文, 行们 in 目标.items():
    路 = os.path.join(根, 文)
    源 = io.open(路, encoding="utf-8").read()
    表 = 函数表(源)
    行文 = 源.splitlines()
    print("=" * 20, 文)
    for 号 in 行们:
        内 = 找所在(表, 号)
        原 = 行文[号 - 1].strip()
        print("\n[%s:%d] %s" % (文, 号, 原))
        if 内 is None:
            print("   所在：模块顶（不在任何函数里）")
            continue
        print("   所在：%s  (%d-%d)" % (内[2], 内[0], 内[1]))
        调 = re.findall(r"([\w\u4e00-\u9fa5]+)\s*\(", 原)
        调 = [c for c in 调 if c not in ("print", "str", "int", "len", "range")]
        print("   这一行调了：%s" % (", ".join(sorted(set(调))) or "（无）"))
        叫 = 搜调用(内[3])
        外 = [x for x in 叫 if not x.startswith(路)]
        print("   这个函数全库被调 %d 处（本文件外 %d 处）" % (len(叫), len(外)))
        for x in 外[:6]:
            print("      " + x)
