# -*- coding: utf-8 -*-
"""历史回填 20261120-1932：核账与散标。

一、三份轴文件 sha256（备份前值从备份目录的 哈希.json 读）。
二、轴改动账.jsonl 第 180 行起这一趟的条目：码分布 + 非零明细。
三、抽三段（11-19 B、11-20 H、11-20 M）把轴正本那一行起止与页头第一行贴出来。
"""
import hashlib
import json
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
备份 = os.path.join(根, ".dsh-switchman", "backups", "历史回填-20261120-1932")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


要算 = [os.path.join(根, "记忆", "轴", "2026-11-19.md"),
        os.path.join(根, "记忆", "轴", "2026-11-20.md"),
        os.path.join(根, "记忆", "轴.md")]
with open(os.path.join(备份, "哈希.json"), encoding="utf-8") as f:
    旧 = json.load(f)["备份前"]

print("== sha256 前后 ==")
for p in 要算:
    k = os.path.relpath(p, 根)
    a, b = 旧[k], sha(p)
    print("%s\n  前 %s\n  后 %s\n  变 %s" % (k, a, b, "变了" if a != b else "没动"))

print("== 轴改动账 第 180 行起 ==")
账路 = os.path.join(根, ".dsh-switchman", "state", "轴改动账.jsonl")
with open(账路, encoding="utf-8") as f:
    行们 = f.readlines()
新 = 行们[179:]
print("新增条目 %d 条" % len(新))
码统 = {}
非零 = []
for 行 in 新:
    try:
        条 = json.loads(行)
    except ValueError:
        print("非 json 行：%s" % 行[:120])
        continue
    码统[str(条.get("码"))] = 码统.get(str(条.get("码")), 0) + 1
    if 条.get("码") not in (0, 2):
        非零.append(行.strip())
    print("%s 天=%s 动作=%s 码=%s 段=%s 文件=%s"
          % (条.get("at"), 条.get("天"), 条.get("动作"), 条.get("码"),
             [(s.get("号"), s.get("起"), s.get("止")) for s in (条.get("段") or [])],
             os.path.basename(str(条.get("文件") or ""))))
print("码分布：%s" % json.dumps(码统, ensure_ascii=False))
print("非零明细：%s" % (json.dumps(非零, ensure_ascii=False) if 非零 else "无"))

print("== 抽三段对照 ==")
样本 = [("2026-11-19", "B", "03.24-04.26"),
        ("2026-11-20", "H", "06.42-08.00"),
        ("2026-11-20", "M", "12.50-13.22")]
for 天, 号, 目录 in 样本:
    with open(os.path.join(根, "记忆", 天, 目录, 目录 + "-对话.md"), encoding="utf-8") as f:
        页头 = f.readline().rstrip("\n")
    轴路 = os.path.join(根, ".dsh-switchman", "axis", "正本", "轴", 天 + ".md")
    with open(轴路, encoding="utf-8") as f:
        轴行 = [l.rstrip("\n") for l in f if l.startswith("- %s " % 号)]
    print("%s %s\n  页头：%s\n  轴正本：%s" % (天, 号, 页头,
                                            (轴行[0][:70] if 轴行 else "（没找到轴行）")))

print("== 视图轴行同步抽查（记忆\\轴）==")
for 天, 号, 目录 in 样本:
    路 = os.path.join(根, "记忆", "轴", 天 + ".md")
    with open(路, encoding="utf-8") as f:
        行 = [l.rstrip("\n") for l in f if l.startswith("- %s " % 号)]
    print("%s %s 视图：%s" % (天, 号, 行[0][:70] if 行 else "（没找到）"))
