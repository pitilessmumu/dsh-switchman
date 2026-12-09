# -*- coding: utf-8 -*-
"""按同源名字重算 17 行的判格准率（纯离线，不调模型）。
判出名 → 净()（去坐标后缀）→ 旧名映射 → 柜格名；再跟真值格求交。
"""
import ast, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")

def 净(n):
    s = str(n or "").strip()
    return re.sub(r"[（(][^（）()]*架\s*\d+\.\d+[）)]\s*$", "", s).strip()

# 15 条 v3 之前的旧条目名 → 柜格名。空字符串=柜里已没有这一格（存疑，记「旧名无对应」）
旧名 = {
    "换壳（自动开新会话这件事）": "换壳",
    "鼠标侧键听写": "侧键",
    "摘要引擎从 3B 换到 7B": "",          # 存疑：可能并入「本地模型」
    "记忆检索（四层编号：A 切分 / B 召回 / C 排序 / D 判决）": "检索层",
    "记忆该怎么做（还没开工）": "",          # 存疑
    "球和桌面挂件融合（2026-11-01 09:35 立项，还没开工）": "球（挂件）",
    "说话和变声那套链（2026-10-30 定，2026-11-02 从流水账补成条目）": "说话方式",
    "后台服务起子进程别弹黑窗（2026-11-01 20:29 修好）": "",   # 存疑：hookd/钩子
    "任务先派鸡蛋（2026-11-01 10:15 定，当天放宽）": "",       # 存疑
    "电池坏了要报告并停手（2026-11-01 21:00 定）": "",         # 存疑
    "悬浮球（球）": "球（挂件）",
    "时间轴（顺时间爬的那条腿）": "时间轴",
    "音表（语音转文字的错字兜底）": "",       # 存疑
    "错题集（踩过的坑）": "错题集",
    "中文结构（中文何时算说完、词边界怎么划）": "中文结构",
}

def 翻名(名):
    if 名 in 旧名:
        return 旧名[名] or None
    return 净(名)

行们 = []
p = os.path.join(".dsh-switchman", "run", "分拣尺.out.txt")
with open(p, encoding="utf-8") as f:
    头 = f.readline().rstrip("\n").split("\t")
    for ln in f:
        c = ln.rstrip("\n").split("\t")
        if len(c) < len(头):
            continue
        行们.append(dict(zip(头, c)))

n应进 = 0; n门开 = 0; n判对 = 0; n旧名 = 0; n空 = 0
for r in 行们:
    真值 = set(ast.literal_eval(r["真值格"])) if r["真值格"] else set()
    判出 = ast.literal_eval(r["判出名"])
    翻 = [翻名(x) for x in 判出]
    定 = set(x for x in 翻 if x)
    无对应 = [x for x in 判出 if 翻名(x) is None]
    对 = bool(定 & 真值)
    应进 = bool(真值)
    if 应进: n应进 += 1
    if r["外呼"] == "问了": n门开 += 1
    if not 判出: n空 += 1
    if 无对应: n旧名 += 1
    if 应进 and r["外呼"] == "问了" and 对: n判对 += 1
    print("%02s 应进%-1s 外呼%-4s 真值%-2d 判出%-2d 翻后%-2d 对%-1s %s%s"
          % (r["序"], "是" if 应进 else "否", r["外呼"], len(真值), len(判出), len(定),
             "是" if 对 else "否", "／".join(sorted(真值))[:30],
             ("   ← 旧名无对应：" + "／".join(x[:12] for x in 无对应)) if 无对应 else ""))

门开分母 = sum(1 for r in 行们 if ast.literal_eval(r["真值格"]) if True)
print()
print("应进抽屉 %d｜门开 %d｜判对 %d｜判格准率 %.0f%%｜判出为空 %d 道｜判到旧名无对应 %d 道"
      % (n应进, n门开, n判对, 100.0*n判对/n门开 if n门开 else 0, n空, n旧名))
