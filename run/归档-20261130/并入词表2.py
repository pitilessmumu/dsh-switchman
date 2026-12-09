# -*- coding: utf-8 -*-
"""并入第二批 26 条（WB 二轮候选里 ≥4 次的那批）：先备份，再追加，报行数与哈希。"""
import os, shutil, hashlib, datetime

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
词表 = os.path.join(W, r".dsh-switchman\v3\run\共用\册\词表.txt")
戳 = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

加 = """时轴 段表 轮号 待点头 派生件 图书管理员 出卷 轴戳 时间词 时间主轴 噪声阀 拒名单 进门闸
段数守卫 孤证闸 针单 空壳排除 尾问 块无轴 工具层 硬档 针行 时间窗 空壳页 抽屉柜 针数守卫""".split()

原 = [l.rstrip("\n") for l in open(词表, encoding="utf-8-sig") if l.strip()]
已有 = set(原)
真的加 = [w for w in 加 if w not in 已有]

本地 = os.path.join(W, r".dsh-switchman\backups", "词表-第二批前-%s.txt" % 戳)
shutil.copy2(词表, 本地)
try:
    shutil.copy2(词表, os.path.join(r"E:\家里备份\backups", "词表-第二批前-%s.txt" % 戳))
    E结果 = "E 盘也备了一份"
except Exception as e:
    E结果 = "E 盘没写成：%s" % e

全 = 原 + 真的加
open(词表, "w", encoding="utf-8", newline="\n").write("\n".join(全) + "\n")
h1 = hashlib.sha1(open(本地, "rb").read()).hexdigest()[:8]
h2 = hashlib.sha1(open(词表, "rb").read()).hexdigest()[:8]
print("备份 %s（%s）" % (本地, E结果))
print("行数 %d → %d（这一批加 %d 条：%s）" % (len(原), len(全), len(真的加), " ".join(真的加)))
print("sha1 前8：%s → %s" % (h1, h2))
