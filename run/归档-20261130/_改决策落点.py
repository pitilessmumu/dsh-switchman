import io, os, shutil
ws = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
v3 = os.path.join(ws, ".dsh-switchman", "v3")

# 1) 决策表改写到状态目录（正本只读，生成物不往正本里塞）
p = os.path.join(v3, "run", "共用", "册", "重建索引.py")
t = io.open(p, encoding="utf-8").read()
old = '    目标 = Path(写回) if 写回 else (路径.记忆柜() / "决策索引.md")'
new = ('    # 落到状态目录，不落正本：正本只读，生成物不往家里塞（木木 03:23「它只是一份文本」，\n'
       '    # 生成的东西不算家里的账）。语料那一步专门认这个位置。\n'
       '    目标 = Path(写回) if 写回 else (路径.状态() / "决策索引.md")')
assert old in t
t = t.replace(old, new, 1)
io.open(p, "w", encoding="utf-8").write(t)

# 2) 语料那一步：决策索引从状态目录读，别的照旧从正本读
q = os.path.join(v3, "旧", "run", "mem-to-corpus.py")
u = io.open(q, encoding="utf-8").read()
old2 = '        src = MEM / (name + ".md")'
new2 = ('        # 决策索引是现扫出来的（V3 本体那 90 条注记），住在状态目录；\n'
        '        # 别的十四个都是从正本读。这一条不许从正本读——正本里那份是 V2 的旧表，已经归档进抽屉了。\n'
        '        src = (状态 / "决策索引.md") if name == "决策索引" else (MEM / (name + ".md"))')
assert old2 in u
u = u.replace(old2, new2, 1)
io.open(q, "w", encoding="utf-8").write(u)

# 3) 段日期账搬过去（旧的还在抄本目录里，拷一份到状态目录，别丢）
src = os.path.join(ws, ".dsh-switchman", "sandbox-v3", "记忆", "段日期.json")
dst = os.path.join(ws, ".dsh-switchman", "sandbox-v3", "state", "段日期.json")
os.makedirs(os.path.dirname(dst), exist_ok=True)
if os.path.isfile(src) and not os.path.isfile(dst):
    shutil.copy2(src, dst)
print("段日期账:", os.path.isfile(dst), os.path.getsize(dst) if os.path.isfile(dst) else 0)
print("ok")
