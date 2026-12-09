"""把新注入的两句输出落到文件，并列出它挑中的小节标题。只读。"""
import os
import re
import subprocess

WS = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
PY = os.path.join(WS, ".dsh-switchman", "voice", ".venv", "Scripts", "python.exe")
NEW = os.path.join(WS, ".dsh-switchman", "memory", "inject.py")
OUT = os.path.join(WS, ".dsh-switchman", "tools")
env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")

for tag, q in (("换壳", "换壳名字验过没有"), ("火星", "zzz 火星 无关 zzz")):
    p = subprocess.run([PY, NEW, "--问", q], capture_output=True, env=env,
                       cwd=WS, timeout=300)
    so = p.stdout.decode("utf-8", "replace")
    with open(os.path.join(OUT, "注入-%s.txt" % tag), "w", encoding="utf-8") as f:
        f.write(so)
    print("==", tag, len(so.strip()), "字")
    for line in so.splitlines():
        if line.startswith("【") or line.startswith("· "):
            print("   ", line[:70])
