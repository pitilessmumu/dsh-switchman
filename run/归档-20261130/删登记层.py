# coding: utf-8
"""把 排号 的文件登记那一层删掉（木木 2026-11-28 00:49：一个集合加排序就够了）。

只删 _排号实现 这一个函数体；删前备份，删后打印行数并核对边界。
"""
import io
import os
import shutil
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

路 = os.path.join(".dsh-switchman", "v3", "run", "模块", "写轴", "轴本体.py")
备 = os.path.join(".dsh-switchman", "backups",
                  "轴本体.py.删登记层前-%s.bak" % datetime.now().strftime("%Y%m%d-%H%M"))
shutil.copy2(路, 备)
print("备份：%s" % 备)

行们 = io.open(路, encoding="utf-8").read().splitlines(keepends=True)
print("删前 %d 行" % len(行们))
起, 止 = 470, 544
if not 行们[起 - 1].lstrip().startswith("def _排号实现("):
    raise SystemExit("行号对不上：%d 是 %r" % (起, 行们[起 - 1][:50]))
print("删 %d-%d：%s" % (起, 止, 行们[起 - 1].strip()[:40]))
del 行们[起 - 1:止]
# 顺手把多出来的空行收掉：删完这儿会连着三四个空行
while 起 - 2 < len(行们) and 行们[起 - 2].strip() == "" and 行们[max(0, 起 - 3)].strip() == "":
    del 行们[起 - 2]
io.open(路, "w", encoding="utf-8", newline="").write("".join(行们))
print("删后 %d 行" % len(行们))
