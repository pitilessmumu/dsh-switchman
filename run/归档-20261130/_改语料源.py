import io, re
p = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\旧\run\mem-to-corpus.py"
t = io.open(p, encoding="utf-8").read()
orig = t

t = t.replace('STAMPF = MEM / "段日期.json"', 'STAMPF = 状态 / "段日期.json"', 1)
t = t.replace('(MEM / "缺日期.md").write_text(', '(状态 / "缺日期.md").write_text(', 1)
t = t.replace('% (len(MISS), MEM / "缺日期.md")', '% (len(MISS), 状态 / "缺日期.md")', 1)

old_axis = '''    axis_dir = MEM / "轴"
    if not axis_dir.is_dir():
        return 0'''
new_axis = '''    # 2026-11-13 03:24：轴不再进语料。以前抄本里有个 记忆\\轴 的旧镜像，后来那目录干脆没了，
    # 于是库里 173 条轴行全走 axis_rows 这一路——那才是现在线上跑的口径。
    # 再让轴行进一遍 segments，同一批轴行就有了两个身份：一处改了别处不知道。
    # 轴的真身只有一处（.dsh-switchman\\axis\\正本\\轴），由 db-build 的 collect_axis 收。
    return 0

    axis_dir = MEM / "轴"
    if not axis_dir.is_dir():
        return 0'''
t = t.replace(old_axis, new_axis, 1)

io.open(p, "w", encoding="utf-8").write(t)
print("改了:", t != orig)
print("STAMPF:", 'STAMPF = 状态' in t, "| 缺日期:", '(状态 / "缺日期.md")' in t, "| 轴停:", 'return 0\n\n    axis_dir' in t)
