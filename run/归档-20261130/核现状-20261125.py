# 换壳进门核现状：跑四样，只留结论行（2026-11-25）
import subprocess, sys, os

PY = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\voice\.venv\Scripts\python.exe"
ROOT = r"C:\Users\user\Documents\deepseek-harness\default-workspace"

JOBS = [
    ("全量六件", [PY, r".dsh-switchman\v3\run\共用\工具柜\全量.py"]),
    ("回档自测", [PY, r".dsh-switchman\v3\回档.py", "--试"]),
    ("对账测试", [PY, r".dsh-switchman\run\测试-玻璃对账.py"]),
    ("真对账", [PY, r".dsh-switchman\run\玻璃对账.py"]),
]

for name, cmd in JOBS:
    try:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=600)
        out = (p.stdout or "").strip().splitlines()
        err = (p.stderr or "").strip().splitlines()
        tail = (out[-3:] if out else []) + (err[-2:] if err else [])
        print(f"[{name}] rc={p.returncode}")
        for line in tail:
            print("   " + line[:160])
    except Exception as e:
        print(f"[{name}] 跑挂了: {e}")
