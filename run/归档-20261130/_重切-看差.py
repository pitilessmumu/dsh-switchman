# coding: utf-8
"""看某一天某一段：真页与本页的三份差异概况（只看边界，不贴正文）。
用法：python _重切-看差.py <天> <段>
"""
import io
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
天, 段 = sys.argv[1], sys.argv[2]
真 = os.path.join(根, "记忆", 天, 段)
新 = os.path.join(根, ".dsh-switchman", "tools", "_重切页", 天, 段)


def 行(路):
    if not os.path.isfile(路):
        return None
    return io.open(路, encoding="utf-8").read().splitlines()


for 类 in ("对话", "思考", "接力"):
    件 = "%s-%s.md" % (段, 类)
    a, b = 行(os.path.join(真, 件)), 行(os.path.join(新, 件))
    print("-- %s 真=%s 新=%s" % (类, len(a) if a is not None else "缺", len(b) if b is not None else "缺"))
    if a is None or b is None:
        continue
    集a, 集b = set(a), set(b)
    print("   公共行=%d 只真=%d 只新=%d" % (len(集a & 集b), len(集a - 集b), len(集b - 集a)))
    真独 = [x for x in a if x not in 集b]
    新独 = [x for x in b if x not in 集a]
    if 真独:
        print("   只真头：" + (真独[0][:90] if 真独[0].strip() else "(空行)"))
        print("   只真尾：" + (真独[-1][:90] if 真独[-1].strip() else "(空行)"))
    if 新独:
        print("   只新头：" + (新独[0][:90] if 新独[0].strip() else "(空行)"))
        print("   只新尾：" + (新独[-1][:90] if 新独[-1].strip() else "(空行)"))
    print("   真首：" + (a[0][:80] if a else ""))
    print("   真尾：" + (a[-1][:80] if a else ""))
    print("   新首：" + (b[0][:80] if b else ""))
    print("   新尾：" + (b[-1][:80] if b else ""))
