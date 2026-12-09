"""把 05:33 的旧 inject.py 拷进 memory 目录跑一遍（只为对照，跑完自己删）。只读源码，不改任何生产文件。"""
import os
import shutil
import subprocess

WS = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
MEM = os.path.join(WS, ".dsh-switchman", "memory")
PY = os.path.join(WS, ".dsh-switchman", "voice", ".venv", "Scripts", "python.exe")
OLD_SRC = r"E:\家里备份\backups\注入六样-20261113-0533\inject.py"
TMP = os.path.join(MEM, "_旧注入对照.py")
env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")

shutil.copyfile(OLD_SRC, TMP)
try:
    for tag, q in (("换壳", "换壳名字验过没有"), ("火星", "zzz 火星 无关 zzz")):
        p = subprocess.run([PY, TMP, "--问", q], capture_output=True, env=env,
                           cwd=WS, timeout=300)
        so = p.stdout.decode("utf-8", "replace")
        print("旧==", tag, len(so.strip()), "字",
              "| 对账/自检/过滤:", any(k in so for k in ("对账", "换壳自检", "过滤")),
              "| 兜底:", "兜底" in so, "| rc=", p.returncode)
        if p.returncode:
            print((p.stderr.decode("utf-8", "replace"))[-300:])
finally:
    if os.path.exists(TMP):
        os.remove(TMP)
