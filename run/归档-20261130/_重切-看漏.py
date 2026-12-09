# coding: utf-8
"""看某天某段某类里「只在真」的行块：全文列出（限 60 行），并标出同一行在真页别处出现过几次。
用法：python _重切-看漏.py <天> <段> <类>
"""
import io
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
天, 段, 类 = sys.argv[1], sys.argv[2], sys.argv[3]
真根 = os.path.join(根, "记忆", 天)
真 = os.path.join(真根, 段, "%s-%s.md" % (段, 类))
新 = os.path.join(根, ".dsh-switchman", "tools", "_重切页", 天, 段, "%s-%s.md" % (段, 类))

a = io.open(真, encoding="utf-8").read().splitlines()
b = io.open(新, encoding="utf-8").read().splitlines()
集b = set(b)
只真 = [x for x in a if x not in 集b]
print("只真行数=%d" % len(只真))
for i, x in enumerate(只真[:60]):
    print("[%02d] %s" % (i, x[:160]))
print("---- 这些行在真页别的段里出现过吗 ----")
命中 = {}
for d, _s, fs in os.walk(真根):
    段名 = os.path.basename(d)
    if 段名 == 段:
        continue
    for f in fs:
        if not f.endswith(".md"):
            continue
        行们 = set(io.open(os.path.join(d, f), encoding="utf-8").read().splitlines())
        for x in 只真:
            if x in 行们:
                命中.setdefault(段名 + "/" + f, 0)
                命中[段名 + "/" + f] += 1
for k, v in sorted(命中.items(), key=lambda kv: -kv[1])[:10]:
    print("  %s 命中 %d 行" % (k, v))
