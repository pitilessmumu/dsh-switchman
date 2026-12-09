# coding: utf-8
"""整天覆盖核对：真页全天所有段的行 vs 新切全天所有段的行，看「只在真」的行有多少、是什么。
主要判断有没有真内容丢（不是段被重排、不是注入块）。主轴文件不参与。
用法：python _重切-日覆盖.py [天 ...]
"""
import io
import os
import re
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
真根 = os.path.join(根, "记忆")
新根 = os.path.join(根, ".dsh-switchman", "tools", "_重切页")

注入 = re.compile(
    r"^\[SWITCHMAN:AXIS\]|^【先说清我醒过来时的处境】|^· 这是本段第一次叫我|^· 我上一轮写的行还在草稿里"
    r"|^· 我上一轮想过什么|^· 现在 \d|^① 先看整体|^② 歪了就整行重写|^③ 对得上|^④ 醒来时上下文"
    r"|^⑤ 顺手写接力|^轴那边只改|^这^⚠️|^③ 不要向木木播报|^\[打\] = 键盘打的"
    r"|^抽自 assistant|^二夏的思考过程|^这一轮写完的接力|^这份是当时的交接文档")


def 读(根, 天):
    out = []
    for d, _s, fs in os.walk(根):
        for f in fs:
            if f.endswith(".md") and f != 天 + "-时间主轴.md":
                out += io.open(os.path.join(d, f), encoding="utf-8").read().splitlines()
    return out


for 天 in (sys.argv[1:] or ["2026-11-%02d" % i for i in range(1, 14)]):
    真, 新 = os.path.join(真根, 天), os.path.join(新根, 天)
    a, b = 读(真, 天), 读(新, 天)
    集a, 集b = set(a), set(b)
    只真 = [x for x in 集a if x not in 集b and x.strip()]
    只新 = [x for x in 集b if x not in 集a and x.strip()]
    真内容 = [x for x in 只真 if not 注入.search(x)]
    print("== %s 真行=%d 新行=%d 只真=%d（其中非注入 %d）只新=%d"
          % (天, len(集a), len(集b), len(只真), len(真内容), len(只新)))
    for x in 真内容[:8]:
        print("   只真：" + x[:110])
    if len(真内容) > 8:
        print("   …共 %d 行" % len(真内容))
