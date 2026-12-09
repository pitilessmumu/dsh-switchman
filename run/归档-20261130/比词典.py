# -*- coding: utf-8 -*-
"""把 WB 那份候选清单跟项目三表 + 试刀词典对一遍，只报事实。只读。"""
import os, re, sys

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
册 = os.path.join(W, r".dsh-switchman\v3\run\共用\册")
WB = os.path.join(W, r"inbox\二夏文档\WB-给二夏-分词自定义词典候选清单-20261118.md")
行话 = os.path.join(W, r".dsh-switchman\分词试刀\行话词典.txt")

def 读表(p):
    词 = set()
    if not os.path.exists(p):
        return 词
    for line in open(p, "r", encoding="utf-8-sig"):
        for cell in re.split(r"[\t,，]", line.strip()):
            cell = cell.strip()
            if cell and not cell.startswith("#"):
                词.add(cell)
    return 词

表 = {}
表["词表.txt"] = 读表(os.path.join(册, "词表.txt"))
for fn in os.listdir(册):
    if fn.endswith(".tsv"):
        表[fn] = 读表(os.path.join(册, fn))
表["试刀行话词典"] = 读表(行话)

# 从 WB 的 md 里抠二级节下的代码块，按节头归组
cand = {}
cur = None
inblk = False
for line in open(WB, "r", encoding="utf-8"):
    s = line.rstrip("\n")
    if s.startswith("###"):
        cur = s.lstrip("# ").strip()
        continue
    if s.strip().startswith("```"):
        inblk = not inblk
        continue
    if inblk and cur:
        for w in s.split():
            w = w.strip()
            if w:
                cand.setdefault(cur, []).append(w)

print("表：", {k: len(v) for k, v in 表.items()})
print()
已有 = []
全新 = []
for sec, words in cand.items():
    print("== " + sec + "（%d）" % len(words))
    for w in words:
        hit = [k for k, v in 表.items() if w in v]
        if hit:
            已有.append((w, hit))
            print("  有 %s  ← %s" % (w, "/".join(hit)))
        else:
            全新.append(w)
            print("  无 %s" % w)
    print()
print("合计：候选 %d，三表/试刀里已有 %d，全新 %d" % (len(已有) + len(全新), len(已有), len(全新)))
print("全新那批：" + " ".join(全新))
