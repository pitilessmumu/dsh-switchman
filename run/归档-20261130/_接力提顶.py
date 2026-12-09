import io
p = r"记忆\接力.md"
t = open(p, encoding="utf-8").read()
head = "## 段界 · 2026-11-17 06:11–06:28（session aef2fa70，到线压缩）"
i = t.rfind(head)
if i < 0:
    print("没找到那块，没动"); raise SystemExit(1)
block = t[i:]
rest = t[:i].rstrip() + "\n"
open(p, "w", encoding="utf-8").write(block.rstrip() + "\n\n" + rest)
print("提到顶部了：块 %d 字，余下 %d 字" % (len(block), len(rest)))
