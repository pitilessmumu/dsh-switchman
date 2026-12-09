import io, os
p = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册\重建索引.py"
t = io.open(p, encoding="utf-8").read()
old = '目标 = Path(写回) if 写回 else (路径.状态() / "决策索引.md")'
new = '目标 = Path(写回) if 写回 else (路径.沙箱() / 路径.登记["状态"] / "决策索引.md")'
assert old in t
io.open(p, "w", encoding="utf-8").write(t.replace(old, new, 1))
# 上一次落错地方的，删掉
bad = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\state\决策索引.md"
if os.path.isfile(bad):
    os.remove(bad)
    print("删掉落错的那份:", bad)
print("ok")
