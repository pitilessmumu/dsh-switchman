# coding: utf-8
"""对账每一份「新切出来的页」与「真页」，只说差在第几行、差的是什么（截断到 90 字）。

跑法：python .dsh-switchman\tools\_页差分.py
"""
import os

新 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\tools\_临时页\2026-11-12"
真 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\记忆\2026-11-12"

目标 = []
for 底, _子, 件们 in os.walk(新):
    for 件 in 件们:
        相 = os.path.relpath(os.path.join(底, 件), 新)
        对 = os.path.join(真, 相)
        if os.path.isfile(对):
            目标.append(相)


def 读(路):
    with open(路, encoding="utf-8", newline="") as f:
        return f.read().split("\n")


for 相 in sorted(目标):
    a, b = 读(os.path.join(新, 相)), 读(os.path.join(真, 相))
    if a == b:
        continue
    print("\n== %s（新 %d 行 / 真 %d 行）" % (相, len(a), len(b)))
    for i in range(max(len(a), len(b))):
        x = a[i] if i < len(a) else "（没有这一行）"
        y = b[i] if i < len(b) else "（没有这一行）"
        if x != y:
            print("  第 %d 行" % (i + 1))
            print("    新：%s" % x[:90])
            print("    真：%s" % y[:90])
            break
    只在新 = len([1 for x in a if x not in b])
    print("  新多出来的行数（粗算）：%d" % 只在新)
