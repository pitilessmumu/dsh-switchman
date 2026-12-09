# -*- coding: utf-8 -*-
"""58 个候选词，逐个过 jieba（HMM=False）看会不会被切碎。只读。"""
import sys, os

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(W, r".dsh-switchman\voice\.venv\Lib\site-packages"))
try:
    import jieba
except ImportError as e:
    print("jieba 不可用：", e)
    sys.exit(2)
jieba.setLogLevel(20)
jieba.initialize()

词 = """玻璃对账 玻璃对账补记 压缩链 空壳检测 虚拟轴 轴模块 改动清单 轴改动清单 重建索引 派子代理
跨零点 视图跟随 生产库 口头禅词典 咀嚼层 三层检索 候选池 调用清单 轮号表 压力板 接力顶 接力块
空壳册 扫虚段 抽屉自检 收口闸 放行闸 数守卫 中文结构 归档结构 检索层 语料口径 原文保底
开源授权 说话方式 思考档位 重复与替身 代码结构 聊天型用户 前因后果 梁文锋 银行卡 探测仪 外审
忧伤 规则 四把尺 原子写 已下架 真空壳 子命令 子智能体 老路名 换壳开关 压缩上下文 流程与做法
扫描虚段 段原文页""".split()

碎 = []
整 = []
for w in 词:
    t = [x for x in jieba.cut(w, HMM=False) if x.strip()]
    if len(t) == 1 and t[0] == w:
        整.append(w)
    else:
        碎.append((w, "/".join(t)))

print("会被切碎的 %d 个：" % len(碎))
for w, t in 碎:
    print("  %s → %s" % (w, t))
print()
print("jieba 本来就整词的 %d 个：" % len(整))
print("  " + " ".join(整))
