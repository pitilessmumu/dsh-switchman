# 备材料第一步：把 11-24、11-25 的钟账重新拍出来（11-25 现在没有，11-24 只拍到 18:23:53）
# 只跑钟索引，不碰轴、不碰页。读会话日志是逐行流式的（钟索引.py:163 _iter_jsonl）。
import subprocess, os, shutil, datetime

WS = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
PY = os.path.join(WS, r".dsh-switchman\voice\.venv\Scripts\python.exe")
MOD = os.path.join(WS, r".dsh-switchman\v3\run")
CLI = os.path.join(MOD, r"模块\写轴\内部\钟索引.py")
CLOCK = os.path.join(WS, r".dsh-switchman\state\clock")
OUT = os.path.join(WS, r".dsh-switchman\work\钟账-补拍-20261125.txt")
BAK = os.path.join(WS, r".dsh-switchman\backups\钟账-补拍前-20261125-1230")

os.makedirs(BAK, exist_ok=True)
for d in ("2026-11-24.txt", "2026-11-25.txt"):
    src = os.path.join(CLOCK, d)
    if os.path.exists(src):
        shutil.copy2(src, BAK)

env = dict(os.environ)
env["PYTHONPATH"] = MOD
lines = []
for day in ("2026-11-24", "2026-11-25"):
    t0 = datetime.datetime.now()
    p = subprocess.run([PY, CLI, "--day", day], cwd=WS, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", env=env, timeout=1800)
    dt = (datetime.datetime.now() - t0).total_seconds()
    lines.append(f"[{day}] rc={p.returncode} 用时={dt:.0f}s")
    if p.stdout.strip():
        lines.append("  " + p.stdout.strip().replace("\n", "\n  ")[-600:])
    if p.stderr.strip():
        lines.append("  stderr: " + p.stderr.strip()[-600:])

for d in ("2026-11-24.txt", "2026-11-25.txt"):
    p = os.path.join(CLOCK, d)
    if os.path.exists(p):
        head = open(p, encoding="utf-8", errors="replace").read().splitlines()[:3]
        lines.append(f"{d} 头三行: " + " | ".join(head))
    else:
        lines.append(f"{d} 还是不存在")

open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("done")
