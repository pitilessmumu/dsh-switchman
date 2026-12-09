# -*- coding: utf-8 -*-
"""核 WB 第二节（六节新增）的候选：在不在现役词表里、jieba 会不会切碎。只读。"""
import os, sys

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(W, r".dsh-switchman\voice\.venv\Lib\site-packages"))
import jieba
jieba.setLogLevel(20)
jieba.initialize()

词表 = {l.strip() for l in open(os.path.join(W, r".dsh-switchman\v3\run\共用\册\词表.txt"), encoding="utf-8-sig") if l.strip()}
print("现役词表 %d 条" % len(词表))

组 = {
 "② 二夏回话里的术语（WB 说这是补漏重点）": "量具 判成 查清 占位 探针 归并 现役 断言 降级 零长 召回 校验 解释器 前缀 候选池 轮号表".split(),
 "③ 两边都高频的核心词": "压缩 点头 检索 交接 模块 代理 模型 代码 程序 原文 清单 路径 备份 结论 工具".split(),
}

建议 = []
for 名, 词们 in 组.items():
    print("\n== " + 名)
    for w in 词们:
        在表 = w in 词表
        t = [x for x in jieba.cut(w, HMM=False) if x.strip()]
        整 = (len(t) == 1 and t[0] == w)
        print("  %-6s 词表%s  jieba%s %s" % (
            w,
            "有" if 在表 else "无",
            "整词" if 整 else "切碎→" + "/".join(t),
            ""))
        if (not 在表) and (not 整):
            建议.append(w)
print("\n真正该补的（词表没有 + jieba 会切碎）：%d 条" % len(建议))
print("  " + " ".join(建议))
