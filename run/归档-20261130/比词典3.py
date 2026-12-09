# -*- coding: utf-8 -*-
"""把「试刀词典里已有但词表没有的」+「WB 清单里核过会被切碎的」并成一份候选，写盘但不接线。"""
import os, re

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
行话 = os.path.join(W, r".dsh-switchman\分词试刀\行话词典.txt")
词表 = os.path.join(W, r".dsh-switchman\v3\run\共用\册\词表.txt")
out = os.path.join(W, r".dsh-switchman\分词试刀\行话词典-合并候选-20261118.txt")

词表词 = {l.strip() for l in open(词表, encoding="utf-8-sig") if l.strip()}
原行 = [l.rstrip("\n") for l in open(行话, encoding="utf-8-sig") if l.strip()]
原词 = [l.split()[0] for l in 原行]

# 试刀里已有、词表里没有的（WB 数的 22 条）
试刀独有 = [w for w in 原词 if w not in 词表词]

# WB 清单 58 条里，jieba 真会切碎的 53 条
WB碎 = """玻璃对账 玻璃对账补记 压缩链 空壳检测 虚拟轴 轴模块 改动清单 轴改动清单 重建索引 派子代理
跨零点 视图跟随 生产库 口头禅词典 咀嚼层 三层检索 候选池 调用清单 轮号表 压力板 接力顶 接力块
空壳册 扫虚段 抽屉自检 收口闸 放行闸 数守卫 中文结构 归档结构 检索层 语料口径 原文保底
开源授权 说话方式 思考档位 重复与替身 代码结构 聊天型用户 梁文锋 外审 四把尺 原子写 已下架
真空壳 子命令 子智能体 老路名 换壳开关 压缩上下文 流程与做法 扫描虚段 段原文页""".split()

去重 = []
见 = set()
for w in 试刀独有 + WB碎:
    if w not in 见 and w not in 词表词:
        见.add(w)
        去重.append(w)

lines = []
lines.append("# 行话词典合并候选 · 2026-11-18 08:4x")
lines.append("# 来源：试刀 31 词里词表没有的 %d 条 + WB 清单核过会被切碎的 %d 条，去重后 %d 条" % (len(试刀独有), len(WB碎), len(去重)))
lines.append("# 状态：仅候选，没接进任何一处。核过 jieba(HMM=False) 会把这些切碎。")
lines.append("# 落正本 词表.txt 要整库重建，等木木签字。")
lines.append("")
for w in 去重:
    lines.append(w + " 100")
open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

print("写出 %s" % out)
print("试刀独有 %d 条 + WB 碎 %d 条 → 去重 %d 条（已剔掉词表里已有的）" % (len(试刀独有), len(WB碎), len(去重)))
print("WB 清单里 jieba 本来就整词、被我剔掉的 5 条：前因后果 银行卡 探测仪 忧伤 规则")
print("单字条目：", [w for w in 去重 if len(w) == 1])
