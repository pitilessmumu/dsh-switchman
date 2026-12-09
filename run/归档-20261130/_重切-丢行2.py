# coding: utf-8
"""按文件统计「同名段旧页有、新页全天找不到」的行数，并标出其中表格行/注入行的占比。
用法：python _重切-丢行2.py <天>
"""
import io
import os
import re
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
天 = sys.argv[1]
真根 = os.path.join(根, "记忆", 天)
新根 = os.path.join(根, ".dsh-switchman", "tools", "_重切页", 天)

注入 = re.compile(
    r"^\[SWITCHMAN|^\[程序\]|^\[打\] = |^【先说清我醒过来|^· 这是本段第一次|^· 我上一轮|^· 现在 \d"
    r"|^[①②③④⑤]|^轴那边只改|^⚠️|^抽自 assistant|^二夏的思考过程|^这一轮写完的接力|^这份是当时的交接文档"
    r"|^你是二夏，接着上一个会话干|^\*\*\[打\] 木木 \[|^\*\*二夏 \[|^【11-|^附：非木木来源|^这些是日志里的"
    r"|^\| 时间 \||^\| --- \||^\| \d|^$")


def 行们(p):
    return io.open(p, encoding="utf-8").read().splitlines()


新全 = set()
for d, _s, fs in os.walk(新根):
    for f in fs:
        if f.endswith(".md"):
            新全.update(行们(os.path.join(d, f)))

表 = {}
for d in sorted(os.listdir(真根)):
    p0 = os.path.join(真根, d)
    if not os.path.isdir(p0) or d not in os.listdir(新根):
        continue
    for f in sorted(os.listdir(p0)):
        p = os.path.join(p0, f)
        if not os.path.isfile(p):
            continue
        n = 0
        for x in 行们(p):
            if x.strip() and x not in 新全 and not 注入.search(x):
                n += 1
        if n:
            表[d + "\\" + f] = n
for k, v in sorted(表.items(), key=lambda kv: -kv[1]):
    print("%5d  %s" % (v, k))
print("合计 %d 行（已剔注入/表格/段头）" % sum(表.values()))
