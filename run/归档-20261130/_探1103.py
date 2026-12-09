# -*- coding: utf-8 -*-
"""一次跑完：11-03 / 11-04 / 11-17 三处现状。只打印结论行。"""
import os, sys, pathlib

W = pathlib.Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
sys.path.insert(0, str(W / ".dsh-switchman" / "v3" / "run"))

def show(p):
    p = pathlib.Path(p)
    if not p.exists():
        print(f"[缺] {p.name}")
        return None
    t = p.read_text(encoding="utf-8", errors="replace")
    print(f"[有] {p.name} {len(t.encode('utf-8'))}B 行{len(t.splitlines())}")
    return t

print("=== 轴视图 ===")
for d in ("2026-11-02", "2026-11-03", "2026-11-04", "2026-11-17"):
    show(W / "记忆" / "轴" / f"{d}.md")

print("=== 钟索引 11-03 ===")
c = W / ".dsh-switchman" / "state" / "clock" / "2026-11-03.txt"
if c.exists():
    lines = c.read_text(encoding="utf-8", errors="replace").splitlines()
    print(f"总 {len(lines)} 行")
    for ln in lines[:6]:
        print("  " + ln)
    print("  ...尾巴...")
    for ln in lines[-4:]:
        print("  " + ln)
else:
    print("[缺] 钟索引 11-03")

print("=== 段表 11-04 头两段 ===")
try:
    from 共用.册 import 段表
    rows = 段表.表(天="2026-11-04")
    for r in rows[:2]:
        print("  " + str(dict(r) if not isinstance(r, str) else r))
    print("11-04 共", len(rows), "段")
    r3 = 段表.表(天="2026-11-03")
    print("11-03 共", len(r3), "段")
    r2 = 段表.表(天="2026-11-02")
    print("11-02 共", len(r2), "段；最后一段：", r2[-1])
except Exception as e:
    print("[段表] 出错:", type(e).__name__, e)

print("=== 11-02 轴里 M 那一行 ===")
a2 = W / "记忆" / "轴" / "2026-11-02.md"
if a2.exists():
    for ln in a2.read_text(encoding="utf-8", errors="replace").splitlines():
        if ln.startswith("- M "):
            print("  " + ln[:300])
            break
