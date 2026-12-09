# -*- coding: utf-8 -*-
"""核 WB 第二轮候选：在不在词表、jieba 切不切碎、轴正本里真出现几次。只读。"""
import os, re, sys

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(W, r".dsh-switchman\voice\.venv\Lib\site-packages"))
import jieba
jieba.setLogLevel(20)
jieba.initialize()

WB = os.path.join(W, r"inbox\二夏文档\WB-回执-二夏分词词典-20261118.md")
词表 = {l.strip() for l in open(os.path.join(W, r".dsh-switchman\v3\run\共用\册\词表.txt"), encoding="utf-8-sig") if l.strip()}
轴dir = os.path.join(W, r".dsh-switchman\axis\正本\轴")
正文 = "\n".join(open(os.path.join(轴dir, f), encoding="utf-8-sig").read() for f in sorted(os.listdir(轴dir)) if f.endswith(".md"))

# 抠两个代码块里的「词 | 次数 | 切法 | 建议」
块 = []
inblk = False
for line in open(WB, encoding="utf-8"):
    s = line.strip()
    if s.startswith("```"):
        inblk = not inblk
        continue
    if inblk and "|" in s and s.split("|")[0].strip() and not s.startswith("词 "):
        块.append(s.split("|"))

print("%-8s %-4s %-4s %-6s %s" % ("词", "表", "真次数", "切法", "建议"))
收 = []
弃 = []
for parts in 块:
    w = parts[0].strip()
    if not w or len(w) > 8 or " " in w:
        continue
    在表 = "有" if w in 词表 else "无"
    # 真出现次数：统计连续文本里非重叠出现
    次 = 正文.count(w)
    t = [x for x in jieba.cut(w, HMM=False) if x.strip()]
    碎 = not (len(t) == 1 and t[0] == w)
    判 = "收" if (在表 == "无" and 碎 and 次 > 0) else "弃"
    if 判 == "收":
        收.append((w, 次))
    else:
        弃.append((w, 在表, 次, "/".join(t) if 碎 else "整词"))
    print("%-8s %-4s %-6d %-6s %s  %s" % (w, 在表, 次, "/".join(t) if 碎 else "整词", 判, (parts[3].strip()[:20] if len(parts) > 3 else "")))

print("\n该收 %d 条：%s" % (len(收), " ".join("%s(%d)" % x for x in 收)))
print("该弃 %d 条：%s" % (len(弃), "；".join("%s[%s,%d次,%s]" % x for x in 弃)))
