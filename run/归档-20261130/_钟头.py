# -*- coding: utf-8 -*-
"""看 19 天钟索引的段头（有没有同一天两个会话号、时间范围是否重复），以及正本在不在。"""
import pathlib, re

W = pathlib.Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
ck = W / ".dsh-switchman" / "state" / "clock"
zb = W / ".dsh-switchman" / "axis" / "正本" / "轴"
for f in sorted(ck.glob("*.txt")):
    heads = [ln for ln in f.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[")]
    flag = ""
    if len(heads) > 1:
        rng = {}
        for h in heads:
            m = re.match(r"^\[(\w+)\] (\d+) 拍 (\S+)$", h)
            if m:
                rng.setdefault(m.group(3), []).append(m.group(1))
        for k, v in rng.items():
            if len(v) > 1:
                flag = f"  ⚠ 同一时间范围两条会话：{k} -> {v}"
    z = zb / f"{f.stem}.md"
    zs = f"正本 {z.stat().st_size}B" if z.exists() else "正本 缺"
    print(f"{f.stem}  段头{len(heads)}  {zs}{flag}")
    if len(heads) != 1:
        for h in heads:
            print("    " + h)
