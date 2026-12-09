# -*- coding: utf-8 -*-
"""盘 17 天的家底：段表段数、老轴行数字数、原文页目录数、正本在不在。用来估批量派发的规模。"""
import pathlib, sys, re

W = pathlib.Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
sys.path.insert(0, str(W / ".dsh-switchman" / "v3" / "run"))
from 共用.册 import 段表  # noqa: E402

天们 = [f"2026-11-{d:02d}" for d in range(1, 19)]
总段 = 总页 = 0
print("天         段  老轴行  老轴字   页目录  正本")
for 天 in 天们:
    try:
        段 = 段表.段数(天=天)
    except Exception as e:
        段 = f"错({type(e).__name__})"
    轴 = W / "记忆" / "轴" / f"{天}.md"
    if 轴.exists():
        t = 轴.read_text(encoding="utf-8", errors="replace")
        行n = len([l for l in t.splitlines() if re.match(r"^- ", l)])
        字 = len(t)
    else:
        行n = 字 = 0
    页d = W / "记忆" / 天
    页数 = len([p for p in 页d.iterdir() if p.is_dir()]) if 页d.exists() else 0
    z = W / ".dsh-switchman" / "axis" / "正本" / "轴" / f"{天}.md"
    zs = f"{z.stat().st_size}B" if z.exists() else "缺"
    if isinstance(段, int):
        总段 += 段
    总页 += 页数
    print(f"{天} {str(段):>3}  {行n:>5}  {字:>7}  {页数:>6}  {zs}")
print(f"合计段 {总段}，页目录 {总页}")
