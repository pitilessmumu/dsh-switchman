# 按行号抽外审点名的段落，一次打完，带行号
import io
import sys

W = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman"
TARGETS = [
    (r"v3\run\模块\注入\__init__.py", 95, 125),
    (r"v3\run\模块\注入\__init__.py", 485, 515),
    (r"v3\run\模块\注入\__init__.py", 700, 720),
    (r"tools\补语料.py", 90, 126),
    (r"v3\run\共用\册\暂存箱.py", 520, 566),
    (r"run\记针单.py", 68, 110),
    (r"v3\run\共用\册\提料.py", 70, 112),
]

out = io.StringIO()
for rel, a, b in TARGETS:
    path = W + "\\" + rel
    out.write("\n===== %s  %d-%d\n" % (rel, a, b))
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except OSError as e:
        out.write("读不到：%s\n" % e)
        continue
    for i in range(a, min(b, len(lines)) + 1):
        out.write("%5d| %s" % (i, lines[i - 1]))
text = out.getvalue()
sys.stdout.buffer.write(text.encode("utf-8"))
