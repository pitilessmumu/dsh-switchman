# coding: utf-8
"""挖掉旧压缩链的两个死口：cmd_sanitize 与 cmd_land（只删这两个函数体，连带的小件第二轮再说）。

删之前先备份；删完打印前后行数与边界三行，人工核一眼。
"""
import io
import os
import shutil
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

路 = os.path.join(".dsh-switchman", "v3", "run", "模块", "写轴", "轴本体.py")
备份目录 = os.path.join(".dsh-switchman", "backups")
戳 = datetime.now().strftime("%Y%m%d-%H%M")
备 = os.path.join(备份目录, "轴本体.py.挖死口前-%s.bak" % 戳)
os.makedirs(备份目录, exist_ok=True)
shutil.copy2(路, 备)
print("备份：%s" % 备)

行们 = io.open(路, encoding="utf-8").read().splitlines(keepends=True)
print("删前 %d 行" % len(行们))

# (起, 止, 该行必须以什么开头) —— 从后往前删，免得行号错位
段们 = [(2533, 3056, "def cmd_land("), (1898, 2000, "def cmd_sanitize(")]
for 起, 止, 头 in 段们:
    实 = 行们[起 - 1].strip()
    if not 实.startswith(头.rstrip("(")):
        raise SystemExit("行号对不上：%d 行是 %r，该是 %r" % (起, 实[:40], 头))
    print("删 %d-%d：%s … %s" % (起, 止, 实[:40], 行们[止 - 1].strip()[:40]))
    del 行们[起 - 1:止]

io.open(路, "w", encoding="utf-8", newline="").write("".join(行们))
print("删后 %d 行" % len(行们))
