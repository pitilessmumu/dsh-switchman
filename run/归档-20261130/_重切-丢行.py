# coding: utf-8
"""真正的内容丢失核对：只看「同名段」（要被新页覆盖的那些）。
对每条旧行：在真页同名段里出现、但在新切全天任何页里都找不到 → 才算丢。
只存在旧段目录（要挪进 _旧段 的那些）的内容不算丢，整目录保留。
用法：python _重切-丢行.py [天 ...]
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
    r"|^⑤ 顺手写接力|^轴那边只改|^⚠️ 记忆|^③ 不要向木木播报|^\[打\] = 键盘打的"
    r"|^抽自 assistant|^二夏的思考过程|^这一轮写完的接力|^这份是当时的交接文档")


def 行集(根):
    out = set()
    for d, _s, fs in os.walk(根):
        for f in fs:
            if f.endswith(".md"):
                out.update(io.open(os.path.join(d, f), encoding="utf-8").read().splitlines())
    return out


for 天 in (sys.argv[1:] or ["2026-11-%02d" % i for i in range(1, 14)]):
    真, 新 = os.path.join(真根, 天), os.path.join(新根, 天)
    if not os.path.isdir(新):
        print("== %s 新切不存在" % 天)
        continue
    新全 = 行集(新)
    真段 = sorted(x for x in os.listdir(真) if os.path.isdir(os.path.join(真, x)))
    新段 = set(x for x in os.listdir(新) if os.path.isdir(os.path.join(新, x)))
    丢 = []
    for 段 in 真段:
        if 段 not in 新段:
            continue
        for f in os.listdir(os.path.join(真, 段)):
            p = os.path.join(真, 段, f)
            if not os.path.isfile(p):
                continue
            for x in io.open(p, encoding="utf-8").read().splitlines():
                if x.strip() and x not in 新全 and not 注入.search(x):
                    丢.append((段, f, x))
    print("== %s 同名段共 %d 个，真内容行在新页里找不到：%d 行" % (天, len(真段), len(丢)))
    for 段, f, x in 丢[:10]:
        print("   %s\\%s：%s" % (段, f, x[:100]))
