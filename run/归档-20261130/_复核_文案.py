# -*- coding: utf-8 -*-
"""复审用：看两份对账 json 的骨架（条数/键/err/跳过/秒），并做 老print↔新_记 文案逐字重建。只读。"""
import ast
import io
import json
import os
import re

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(根, "tools")
a = json.load(io.open(os.path.join(T, "找相关-基线.json"), encoding="utf-8"))
b = json.load(io.open(os.path.join(T, "找相关-搬后.json"), encoding="utf-8"))

print("=== 基线 keys ===")
for k in a:
    v = a[k]
    print(k, "| err=", v.get("err"), "| 秒=", v.get("秒"),
          "| route=", (v.get("res") or {}).get("route"),
          "| 键=", sorted((v.get("res") or {})))
print("=== 搬后 keys ===")
for k in b:
    v = b[k]
    print(k, "| err=", v.get("err"), "| 秒=", v.get("秒"),
          "| route=", (v.get("res") or {}).get("route"),
          "| segs=", len((v.get("res") or {}).get("segs") or []),
          "| 跳过=", len((v.get("res") or {}).get("跳过") or []))
print("相同 key 集合:", set(a) == set(b), len(a), len(b))
print("q 序列一致:", [a[k]["q"] for k in a] == [b[k]["q"] for k in b])
print("kw 一致:", [a[k]["kw"] for k in a] == [b[k]["kw"] for k in b])

# --- 老 print 文案 vs 新 _记 文案：literal 重建 ---
老件 = os.path.join(根, "backups", "WB-手术前留底-20261112-1041", "②V3工地手术前", "hybrid.py")
新件 = os.path.join(根, "v3", "run", "共用", "册", "找相关.py")


def base_of(node):
    """把 print/ _记 的文案参数拆成 (字面模板, 格式元数)。"""
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
        return node.left, node.right
    return node, None


def const_str(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    return None


def 收(p, 老):
    src = io.open(p, encoding="utf-8").read()
    tree = ast.parse(src)
    out = []
    for n in ast.walk(tree):
        if not isinstance(n, ast.Call):
            continue
        f = n.func
        名 = f.id if isinstance(f, ast.Name) else (f.attr if isinstance(f, ast.Attribute) else None)
        if 老:
            if 名 != "print":
                continue
            if not any(kw.arg == "file" and isinstance(kw.value, ast.Attribute) and kw.value.attr == "stderr"
                       for kw in n.keywords):
                continue
            out.append((n.lineno, None, n.args[0] if n.args else None))
        else:
            if 名 != "_记":
                continue
            out.append((n.lineno, n.args[1] if len(n.args) > 1 else None,
                        n.args[2] if len(n.args) > 2 else None))
    return sorted(out, key=lambda x: x[0])


老表 = 收(老件, True)
新表 = 收(新件, False)
print("\n=== 文案重建（老 %d / 新 %d）===" % (len(老表), len(新表)))
for i, (ol, _z, olit) in enumerate(老表):
    o, op = base_of(olit)
    otext = const_str(o)
    if i >= len(新表):
        print("!! 新件没有对应第 %d 条 (老行 %d)" % (i + 1, ol))
        continue
    nl, n步, nlit = 新表[i]
    n, np_ = base_of(nlit)
    ntext = const_str(n)
    步 = const_str(n步) if n步 is not None else None
    if otext is None or ntext is None:
        print("行 %d→%d 文案不是纯字面（老 %r / 新 %r）" % (ol, nl, type(o).__name__, type(n).__name__))
        continue
    cand = [ntext]
    if 步:
        cand.append(步 + ntext)
    ok = otext in cand
    尾 = "OK" if ok else "!!文案不同"
    print("%2d) 老 %d → 新 %d  步=%s  老%d字/新%d字  %s"
          % (i + 1, ol, nl, 步, len(otext), len(ntext) + (len(步) if 步 else 0), 尾))
    if not ok:
        print("    老: %r" % otext)
        print("    新: %r" % ntext)
    if (op is None) != (np_ is None):
        print("    !!格式参数不一致 老=%s 新=%s" % (type(op).__name__, type(np_).__name__))
