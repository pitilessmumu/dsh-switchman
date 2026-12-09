# coding: utf-8
"""切页那段「插线上拿 attrib」按行号删干净（上一遍文本没对上，因为注释里是两个反斜杠）"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
W = W.replace("\u5de5\u5730", "v3")
p = os.path.join(W, ".dsh-switchman", "v3", "run", "模块", "切页", "__init__.py")
lines = io.open(p, encoding="utf-8").read().splitlines(True)

i = next(k for k, l in enumerate(lines) if l.startswith("_线上 = str(共用.调("))
j = next(k for k, l in enumerate(lines) if l.startswith("from attrib import is_human"))
# 往上把紧挨着的注释块也吃掉（"# 这是全文件唯一一处…" 那几行）
a = i
while a > 0 and lines[a - 1].startswith("#"):
    a -= 1
新 = ["# 归属判据已经进册（2026-11-13），不再往 sys.path 插「线上」，也不再从两棵树里挑一份。\n",
      "from 共用.册.归属 import is_human, is_program  # noqa: E402\n"]
lines[a:j + 1] = 新
io.open(p, "w", encoding="utf-8", newline="").write("".join(lines))
print("切页：删了 %d 行临时依赖，换成一行按名字拿" % (j - a + 1 - 0))
print("".join(lines[a - 1:a + 2]) if a > 0 else "".join(lines[:3]))
