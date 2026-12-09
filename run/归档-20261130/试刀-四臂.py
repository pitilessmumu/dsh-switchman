# -*- coding: utf-8 -*-
"""四臂试刀：同一份轴正本语料，四把刀切，比谁把我们的行话留成整词。只读语料，不改任何表、不建库。

A 旧二元组（单字丢）      —— 11-05 之前那把，作对照
B 现役：词表147 + jieba(HMM=False) —— 真刀
C 现役 + HMM=True         —— 模型那半打开
D 词表147+候选79（226）+ jieba(HMM=False) —— 喂饱词表
"""
import os, re, json, sys

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(W, r".dsh-switchman\voice\.venv\Lib\site-packages"))
import jieba
jieba.setLogLevel(20)
jieba.initialize()

册 = os.path.join(W, r".dsh-switchman\v3\run\共用\册")
轴dir = os.path.join(W, r".dsh-switchman\axis\正本\轴")

def 读词(p):
    return [l.strip() for l in open(p, encoding="utf-8-sig") if l.strip()]

词表 = 读词(os.path.join(册, "词表.txt"))
候选 = []
p = os.path.join(W, r".dsh-switchman\分词试刀\行话词典-合并候选-20261118.txt")
for l in open(p, encoding="utf-8-sig"):
    l = l.strip()
    if l and not l.startswith("#"):
        候选.append(l.split()[0])
词表2 = list(dict.fromkeys(词表 + [w for w in 候选 if w not in 词表]))

语料 = []
for fn in sorted(os.listdir(轴dir)):
    if fn.endswith(".md"):
        语料.append(open(os.path.join(轴dir, fn), encoding="utf-8-sig").read())
text = "\n".join(语料)
汉字 = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
print("语料：%d 份轴正本，%d 字，其中汉字 %d" % (len(语料), len(text), 汉字))
print("词表 %d 条，候选 %d 条，合计 %d 条（去重后 %d）" % (len(词表), len(候选), len(词表) + len(候选), len(词表2)))

CJK = re.compile(r"[\u4e00-\u9fff]+")
def 汉字段(s):
    return CJK.findall(s)

def 切_二元组(s):
    out = []
    for run in 汉字段(s):
        for i in range(len(run) - 1):
            out.append(run[i:i + 2])
    return out

def 建三叉(词们):
    t = {}
    for w in 词们:
        d = t
        for ch in w:
            d = d.setdefault(ch, {})
        d[""] = True
    m = max((len(w) for w in 词们), default=1)
    return t, m

def 切_词表加jieba(s, 词们, hmm):
    trie, maxlen = 建三叉(词们)
    out = []
    for run in 汉字段(s):
        i, n, pend = 0, len(run), []
        while i < n:
            ln = 0
            d = trie
            for j in range(i, min(n, i + maxlen)):
                d = d.get(run[j])
                if d is None:
                    break
                if "" in d:
                    ln = j - i + 1
            if ln:
                if pend:
                    out.extend(_残料("".join(pend), hmm))
                    pend = []
                out.append(run[i:i + ln])
                i += ln
            else:
                pend.append(run[i])
                i += 1
        if pend:
            out.extend(_残料("".join(pend), hmm))
    return out

def _残料(s, hmm):
    r = []
    for tok in jieba.cut(s, HMM=hmm):
        tok = tok.strip().lower()
        if tok and len(tok) > 1:   # KEEP_SINGLE=False：jieba 吐的单字丢
            r.append(tok)
    return r

def 量(name, toks, 词表集, 候选集):
    s = set(toks)
    hit1 = sum(1 for w in 词表 if w in s)
    hit2 = sum(1 for w in 候选 if w in s)
    once = sum(1 for t in set(toks) if toks.count(t) == 1) if False else None
    from collections import Counter
    c = Counter(toks)
    once = sum(1 for k, v in c.items() if v == 1)
    return {
        "臂": name,
        "token总数": len(toks),
        "词种": len(c),
        "一次词占比": round(once / max(1, len(c)), 3),
        "每千汉字token": round(len(toks) / 汉字 * 1000, 1),
        "词表命中": "%d/%d" % (hit1, len(词表)),
        "候选命中": "%d/%d" % (hit2, len(候选)),
    }, c

臂们 = []
r, c = 量("A 旧二元组", 切_二元组(text), 词表, 候选); 臂们.append(r)
r, cB = 量("B 现役 词表147+HMM关", 切_词表加jieba(text, 词表, False), 词表, 候选); 臂们.append(r)
r, c = 量("C 现役 HMM开", 切_词表加jieba(text, 词表, True), 词表, 候选); 臂们.append(r)
r, cD = 量("D 词表226+HMM关", 切_词表加jieba(text, 词表2, False), 词表, 候选); 臂们.append(r)

for r in 臂们:
    print(" | ".join("%s=%s" % (k, v) for k, v in r.items()))

# 候选那 79 条：哪几条在语料里根本没出现，哪几条 B 切碎、D 能整词
B集 = set(切_词表加jieba(text, 词表, False))
D集 = set(切_词表加jieba(text, 词表2, False))
无 = [w for w in 候选 if w not in text]
print("\n语料里没出现的候选 %d 条：%s" % (len(无), " ".join(无)))
救回 = [w for w in 候选 if w in text and w not in B集 and w in D集]
print("\nD 比 B 多救回整词 %d 条：%s" % (len(救回), " ".join(救回)))
仍碎 = [w for w in 候选 if w in text and w not in D集]
print("\n喂饱词表后仍没成整词 %d 条：%s" % (len(仍碎), " ".join(仍碎)))

json.dump(臂们, open(os.path.join(W, r".dsh-switchman\分词试刀\四臂-20261118.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n落盘：.dsh-switchman\\分词试刀\\四臂-20261118.json")
