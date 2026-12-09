# -*- coding: utf-8 -*-
"""改前改后逐键对账：基线 json 对 搬后 json，逐键比（跳过 键不参与）。"""
import io
import json
import os

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = json.load(io.open(os.path.join(根, "tools", "找相关-基线.json"), encoding="utf-8"))
b = json.load(io.open(os.path.join(根, "tools", "找相关-搬后.json"), encoding="utf-8"))

忽略 = {"跳过"}
差 = []
新键 = set()
for k in a:
    if k not in b:
        差.append((k, "<整条>", "基线有、搬后没有"))
        continue
    ra, rb = a[k].get("res") or {}, b[k].get("res") or {}
    新键 |= (set(rb) - set(ra)) - 忽略
    for key in sorted((set(ra) | set(rb)) - 忽略):
        if key not in ra:
            差.append((k, key, "搬后多出这个键"))
        elif key not in rb:
            差.append((k, key, "搬后缺这个键"))
        elif ra[key] != rb[key]:
            差.append((k, key, "值不同"))

print("问题条数", len(a), "/", len(b))
print("搬后新增的键（跳过除外）", sorted(新键))
print("不同的键", len(差))
for k, key, why in 差:
    print("  ·", k, "/", key, "——", why)
    ra, rb = a[k].get("res") or {}, b[k].get("res") or {}
    if key in ra and key in rb and isinstance(ra[key], (str, int, float)) and len(str(ra[key])) < 200:
        print("      基线:", ra[key])
        print("      搬后:", rb[key])
print()
print("跳过 表条数/条:", {k: len((v.get("res") or {}).get("跳过") or []) for k, v in b.items()})
for k, v in b.items():
    for x in ((v.get("res") or {}).get("跳过") or []):
        print("  ", k, "→", x)
