import sys, subprocess, os
ws = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(ws, ".dsh-switchman", "v3"))
from run.共用.册 import 重建索引
结 = 重建索引.扫决策()
print("决策表:", 结["表"], 结["文件"], "个文件", 结["条"], "条")
env = dict(os.environ); env["PYTHONIOENCODING"] = "utf-8"
p = subprocess.run([sys.executable, os.path.join(ws, ".dsh-switchman", "v3", "旧", "run", "mem-to-corpus.py")],
                   cwd=ws, env=env, capture_output=True)
尾 = (p.stdout or b"").decode("utf-8", "replace").strip().splitlines()
print("语料 exit=", p.returncode)
for line in 尾[-3:]:
    print("  ", line)
