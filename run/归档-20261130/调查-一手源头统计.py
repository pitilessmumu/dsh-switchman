# -*- coding: utf-8 -*-
"""只读统计：各候选源头目录的文件数 / 字节 / 扩展名分布。不写任何文件。"""
import os, sys, collections

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

WS = r"C:\Users\user\Documents\deepseek-harness\default-workspace"

TARGETS = [
    ("WS\\记忆（全）", os.path.join(WS, "记忆")),
    ("  记忆 根文件（不含子目录）", None),
    ("  记忆\\轴", os.path.join(WS, "记忆", "轴")),
    ("  记忆\\归档", os.path.join(WS, "记忆", "归档")),
    ("  记忆\\tools", os.path.join(WS, "记忆", "tools")),
    ("  记忆\\配置备份", os.path.join(WS, "记忆", "配置备份")),
    ("  记忆\\<日期>\\<段>（13 天）", "DATED"),
    ("WS\\.dsh-switchman\\sandbox-v3\\记忆（全）", os.path.join(WS, ".dsh-switchman", "sandbox-v3", "记忆")),
    ("  沙箱 记忆\\轴", os.path.join(WS, ".dsh-switchman", "sandbox-v3", "记忆", "轴")),
    ("WS\\.dsh-switchman\\sandbox-v3\\抽屉", os.path.join(WS, ".dsh-switchman", "sandbox-v3", "抽屉")),
    ("WS\\.dsh-switchman\\axis\\正本（全）", os.path.join(WS, ".dsh-switchman", "axis", "正本")),
    ("  axis\\正本\\轴", os.path.join(WS, ".dsh-switchman", "axis", "正本", "轴")),
    ("WS\\.dsh-switchman\\sandbox-v3\\index", os.path.join(WS, ".dsh-switchman", "sandbox-v3", "index")),
    ("WS\\.dsh-switchman\\sandbox-v3\\origin\\corpus", os.path.join(WS, ".dsh-switchman", "sandbox-v3", "origin", "corpus")),
    ("WS\\.dsh-switchman\\sandbox-v3\\zhipu\\out", os.path.join(WS, ".dsh-switchman", "sandbox-v3", "zhipu", "out")),
    ("E:\\家里备份\\记忆", r"E:\家里备份\记忆"),
    ("WS\\sandbox-v3", os.path.join(WS, "sandbox-v3")),
]


def walk_stat(root, recurse=True):
    n = 0
    size = 0
    ext = collections.Counter()
    for dirpath, dirnames, filenames in os.walk(root):
        if not recurse:
            dirnames[:] = []
        for fn in filenames:
            p = os.path.join(dirpath, fn)
            try:
                st = os.stat(p)
            except OSError:
                continue
            n += 1
            size += st.st_size
            e = os.path.splitext(fn)[1].lower() or "(无后缀)"
            ext[e] += 1
    return n, size, ext


def fmt(n, size, ext, top=6):
    parts = " ".join("%s×%d" % (k, v) for k, v in ext.most_common(top))
    return "%6d 个  %10d B  %s" % (n, size, parts)


for label, path in TARGETS:
    if path is None:
        root = os.path.join(WS, "记忆")
        n, size, ext = walk_stat(root, recurse=False)
        print("%-40s %s" % (label, fmt(n, size, ext)))
        continue
    if path == "DATED":
        root = os.path.join(WS, "记忆")
        n = size = 0
        ext = collections.Counter()
        days = 0
        for d in sorted(os.listdir(root)):
            full = os.path.join(root, d)
            if os.path.isdir(full) and len(d) == 10 and d[4] == "-" and d[:4] == "2026":
                days += 1
                a, b, c = walk_stat(full)
                n += a
                size += b
                ext.update(c)
        print("%-40s %s  (天=%d)" % (label, fmt(n, size, ext), days))
        continue
    if not os.path.isdir(path):
        print("%-40s 缺目录" % label)
        continue
    n, size, ext = walk_stat(path)
    print("%-40s %s" % (label, fmt(n, size, ext)))

# 点名单文件
SINGLE = [
    ("WS\\记忆\\常设.md", os.path.join(WS, "记忆", "常设.md")),
    ("WS\\记忆\\轴.md（目录页）", os.path.join(WS, "记忆", "轴.md")),
    ("WS\\记忆\\抽屉.md", os.path.join(WS, "记忆", "抽屉.md")),
    ("WS\\.dsh-switchman\\sandbox-v3\\记忆\\轴.md", os.path.join(WS, ".dsh-switchman", "sandbox-v3", "记忆", "轴.md")),
    ("WS\\.dsh-switchman\\axis\\正本\\轴.md", os.path.join(WS, ".dsh-switchman", "axis", "正本", "轴.md")),
]
print("--- 单文件 ---")
for label, p in SINGLE:
    print("%-46s %s" % (label, (os.path.getsize(p) if os.path.isfile(p) else "缺")))
