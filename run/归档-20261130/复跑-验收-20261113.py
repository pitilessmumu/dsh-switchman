# -*- coding: utf-8 -*-
"""复跑送审包那几条验收，只留结论行，落盘一份全文。

只跑只读/临时目录的题；不跑 重建索引 / --写 / --apply。
用法：python tools\复跑-验收-20261113.py
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

WS = Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
V3 = WS / ".dsh-switchman" / "v3"
PY = WS / ".dsh-switchman" / "voice" / ".venv" / "Scripts" / "python.exe"
OUT = WS / ".dsh-switchman" / "work" / "智谱-手术段-20261113" / "证据-复跑-20261113.md"

题 = [
    ("清单", ["run\\main\\main.py", "清单"]),
    ("第一层封板考卷", ["check-layer1.py"]),
    ("进门闸自测", ["run\\共用\\册\\测试_进门.py"]),
    ("自由句-不相关", ["run\\main\\main.py", "今天天气怎么样"]),
    ("自由句-对象", ["run\\main\\main.py", "你觉得我今天谈了个对象怎么样"]),
    ("时间片-11月4号6点", ["run\\main\\main.py", "11月4号早上6点的时间片是什么"]),
    ("查索引", ["run\\main\\main.py", "查索引"]),
    ("切页测试", ["run\\模块\\切页\\测试.py"]),
    ("写轴测试", ["run\\模块\\写轴\\测试.py"]),
    ("子命令绕闸-时间片", ["run\\main\\main.py", "时间片", "今天天气怎么样"]),
]

env = dict(os.environ)
env["PYTHONIOENCODING"] = "utf-8"
env["PYTHONUTF8"] = "1"

块 = []
简 = []
for 名, 参 in 题:
    t0 = time.time()
    try:
        p = subprocess.run([str(PY)] + 参, cwd=str(V3), env=env,
                           capture_output=True, timeout=180)
        出 = (p.stdout or b"").decode("utf-8", "replace").strip()
        错 = (p.stderr or b"").decode("utf-8", "replace").strip()
        码 = p.returncode
    except subprocess.TimeoutExpired:
        出, 错, 码 = "", "TIMEOUT 180s", -1
    秒 = time.time() - t0
    块.append("\n### %s\n\n- 命令：`python %s`\n- exit=%d，用时 %.1fs\n\n```\n%s\n%s```\n"
              % (名, " ".join(参), 码, 秒, 出[:4000], ("\n[stderr]\n" + 错[:1500] + "\n") if 错 else ""))
    首 = 出.splitlines()[0] if 出 else "(无输出)"
    简.append("%s | exit=%d | %s" % (名, 码, 首[:90]))

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("# 复跑证据（2026-11-13 09:1x，机器：本机）\n" + "\n".join(块), encoding="utf-8")
print("\n".join(简))
print("全文 -> %s" % OUT)
