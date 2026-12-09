import io
ws = r"C:\Users\user\Documents\deepseek-harness\default-workspace"

# 1) 重建索引 默认不再抄：语料已经直接读正本，抄一份没人读的柜子纯属多余
p = ws + r"\.dsh-switchman\v3\run\main\main.py"
t = io.open(p, encoding="utf-8").read()
old = '    抄 = "--不抄" not in 参数'
new = ('    # 2026-11-13 03:29：语料改成直接读正本以后，抄柜子这一步没人读了。默认不抄；\n'
       '    # 要抄（比如想留一份离线快照）显式给 --抄。抄正本那支还留着，不删。\n'
       '    抄 = "--抄" in 参数')
assert old in t
t = t.replace(old, new, 1)
t = t.replace('"重建索引 [--不抄] [--不换名]"', '"重建索引 [--抄] [--不换名]"', 1)
io.open(p, "w", encoding="utf-8").write(t)

# 2) 新鲜度改看正本与轴正本，不再看那份没人读的抄本
q = ws + r"\.dsh-switchman\v3\run\共用\册\索引新旧.py"
u = io.open(q, encoding="utf-8").read()
old2 = '    for d, pat in ((路径.记忆柜(), ".md"), (路径.语料(), ".md"), (路径.记忆轴(), ".md")):'
new2 = ('    # 2026-11-13 03:29：改看正本。抄本那一份已经不参与建库了，盯着它等于盯一个空壳——\n'
        '    # 正本天天在长、抄本不动，还会一直报「是新的」，那才是最坏的一种新。\n'
        '    for d, pat in ((路径.记忆(), ".md"), (路径.语料(), ".md"), (路径.轴正本(), ".md")):')
assert old2 in u
io.open(q, "w", encoding="utf-8").write(u.replace(old2, new2, 1))
print("ok")
