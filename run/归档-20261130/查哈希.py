# -*- coding: utf-8 -*-
"""在旧材料里找「哈希」最早的那次讨论（V3 之前）。只读，只打命中行。"""
import os, sys

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
ROOTS = [
    os.path.join(W, "记忆"),
    r"E:\家里备份\记忆",
    os.path.join(W, "inbox", "二夏文档"),
    os.path.join(W, ".dsh-switchman", "sandbox-v3", "抽屉"),
    os.path.join(W, ".dsh-switchman", "sandbox-v3", "state"),
]
SKIP_DIR = {"backups", "vendor", "node_modules", "__pycache__", ".git", "helper"}
SKIP_EXT = {".db", ".zstd", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".pyc", ".lnk"}
MAXBYTES = 4 * 1024 * 1024

hits = []
seen = 0
for root in ROOTS:
    if not os.path.exists(root):
        print("缺：", root)
        continue
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIR]
        for fn in fns:
            ext = os.path.splitext(fn)[1].lower()
            if ext in SKIP_EXT:
                continue
            p = os.path.join(dp, fn)
            try:
                if os.path.getsize(p) > MAXBYTES:
                    continue
                txt = open(p, "r", encoding="utf-8", errors="replace").read()
            except Exception:
                continue
            if "哈希" not in txt:
                continue
            seen += 1
            for i, line in enumerate(txt.splitlines(), 1):
                if "哈希" in line:
                    hits.append((p, i, line.strip()))
                    if len(hits) >= 200:
                        break
            if len(hits) >= 200:
                break
        if len(hits) >= 200:
            break

print("命中文件数 上限记 200 行，实际取到 %d 行" % len(hits))
cur = None
for p, i, line in hits:
    if p != cur:
        cur = p
        print("\n== " + p)
    print("  %d: %s" % (i, line[:180]))
