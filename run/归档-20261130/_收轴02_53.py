import io, os
p = r".dsh-switchman\axis-work\segments\2026-11-17.md"
新 = os.environ["XIN"]
t = io.open(p, encoding="utf-8").read()
行们 = t.split("\n")
改 = 0
for i, l in enumerate(行们):
    if l.startswith("- A 01:49-"):
        行们[i] = 新.strip()
        改 += 1
if 改 != 1:
    raise SystemExit("要改的行不是 1 行（%d），不瞎写" % 改)
io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(行们))
print("轴 4 行，改了 %d 行，现在 %d 字节" % (改, os.path.getsize(p)))
