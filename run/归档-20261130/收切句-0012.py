# coding: utf-8
"""切句收尾：去掉函数里重复的 from . import 时间词，并报出还提 route 的注释行。"""
import io

P = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册\切句.py"
行 = io.open(P, encoding="utf-8").read().splitlines()
新 = [l for l in 行 if l.strip() != "from . import 时间词"]
io.open(P, "w", encoding="utf-8", newline="\n").write("\n".join(新) + "\n")
print("行数 %d -> %d，删了 %d 行重复 import" % (len(行), len(新), len(行) - len(新)))
for i, l in enumerate(新, 1):
    if "route" in l:
        print(i, l.strip()[:120])
