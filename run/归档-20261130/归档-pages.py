# coding: utf-8
"""把 工地\\pages.py 整份挪进 旧\\pages.py，文件头加一行归档说明。

只干这一件：读原文（utf-8）→ 加说明 → 写 旧\\pages.py → 删原地。
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.abspath(os.path.join(HERE, "..", "v3"))
sys.stdout.reconfigure(encoding="utf-8")

源 = os.path.join(V3, "pages.py")
目标 = os.path.join(V3, "旧", "pages.py")
说明 = "# 2026-11-13 起判弯/排异已进册（册\\弯.py），本件归档，不再被调用\n"

文 = io.open(源, "r", encoding="utf-8").read()
行们 = 文.splitlines(True)
if 行们 and 行们[0].lstrip().startswith("#") and "coding" in 行们[0]:
    新 = 行们[0] + 说明 + "".join(行们[1:])
else:
    新 = 说明 + 文
os.makedirs(os.path.dirname(目标), exist_ok=True)
io.open(目标, "w", encoding="utf-8", newline="\n").write(新)
size_旧 = os.path.getsize(目标)
os.unlink(源)
print("归档：%s → %s（%d 字节）；原地址已删" % (源, 目标, size_旧))
