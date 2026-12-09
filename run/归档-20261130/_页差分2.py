# coding: utf-8
"""对账补充：每份不一样的文件，把「真页多出来的第一行」「新页多出来的第一行」摆出来，
再顺手看一眼真页第一条是怎么被写的。只读。

跑法：python .dsh-switchman\tools\_页差分2.py
"""
import os

新 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\tools\_临时页\2026-11-12"
真 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\记忆\2026-11-12"

对 = []
for 底, _子, 件们 in os.walk(新):
    for 件 in 件们:
        相 = os.path.relpath(os.path.join(底, 件), 新)
        if os.path.isfile(os.path.join(真, 相)):
            对.append(相)


def 读(路):
    with open(路, encoding="utf-8", newline="") as f:
        return f.read().split("\n")


for 相 in sorted(对):
    a, b = 读(os.path.join(新, 相)), 读(os.path.join(真, 相))
    if a == b:
        continue
    集a, 集b = set(a), set(b)
    真多 = [x for x in b if x not in 集a]
    新多 = [x for x in a if x not in 集b]
    print("\n== %s（新 %d 行 / 真 %d 行；真多 %d 行，新多 %d 行）"
          % (相, len(a), len(b), len(真多), len(新多)))
    print("  新前 6 行：%r" % (a[:6],))
    print("  真前 6 行：%r" % (b[:6],))
    for x in 真多[:3]:
        print("  真多出：%s" % x[:100])
    for x in 新多[:3]:
        print("  新多出：%s" % x[:100])
