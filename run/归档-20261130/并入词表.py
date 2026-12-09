# -*- coding: utf-8 -*-
"""并入 79 条行话进正本词表：先备份，再追加，报行数与哈希。"""
import os, shutil, hashlib, datetime

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
词表 = os.path.join(W, r".dsh-switchman\v3\run\共用\册\词表.txt")
候选 = os.path.join(W, r".dsh-switchman\分词试刀\行话词典-合并候选-20261118.txt")
戳 = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

原 = [l.rstrip("\n") for l in open(词表, encoding="utf-8-sig") if l.strip()]
新词 = []
for l in open(候选, encoding="utf-8-sig"):
    l = l.strip()
    if l and not l.startswith("#"):
        新词.append(l.split()[0])
已有 = set(原)
加 = [w for w in dict.fromkeys(新词) if w not in 已有]

# 备份：本地 backups + E 盘（E 盘先试，不行就记一笔）
本地 = os.path.join(W, r".dsh-switchman\backups", "词表-并入前-%s.txt" % 戳)
os.makedirs(os.path.dirname(本地), exist_ok=True)
shutil.copy2(词表, 本地)
E备份 = os.path.join(r"E:\家里备份\backups", "词表-并入前-%s.txt" % 戳)
try:
    os.makedirs(os.path.dirname(E备份), exist_ok=True)
    shutil.copy2(词表, E备份)
    E结果 = E备份
except Exception as e:
    E结果 = "E 盘没写成：%s" % e

全 = 原 + 加
open(词表, "w", encoding="utf-8", newline="\n").write("\n".join(全) + "\n")

h1 = hashlib.sha1(open(本地, "rb").read()).hexdigest()[:8]
h2 = hashlib.sha1(open(词表, "rb").read()).hexdigest()[:8]
print("备份：%s" % 本地)
print("E 盘：%s" % E结果)
print("行数 %d → %d（加了 %d 条）" % (len(原), len(全), len(加)))
print("sha1 前8：%s → %s" % (h1, h2))
print("加的是：%s" % " ".join(加))
