# -*- coding: utf-8 -*-
"""复审用：转导壳 hybrid.py 在「别的目录 / 绝对路径 / 按名字 import」三种拉法下成不成。
只读，不跑检索（只 import，不调 search）。"""
import importlib.util
import os
import subprocess
import sys

T = os.path.dirname(os.path.abspath(__file__))
根 = os.path.dirname(T)
V3 = os.path.join(根, "v3")
PY = sys.executable


def 跑(说明, cwd, code):
    p = subprocess.run([PY, "-c", code], cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    尾巴 = (p.stdout.strip() + " | " + p.stderr.strip().splitlines()[-1] if p.stderr.strip() else p.stdout.strip())
    print("[%s]\n   cwd=%s\n   rc=%d  %s" % (说明, cwd, p.returncode, 尾巴[:400]))
    return p.returncode


# 1) 工作目录不在 v3，只把 v3 的父目录塞进去 → 找不到 hybrid（正常）
跑("别的目录，sys.path 里没有 v3", T, "import hybrid")

# 2) 别的目录当工作目录，显式把 v3 塞进 sys.path 再按名字拉
跑("别的目录，显式 sys.path.insert v3", T,
   "import sys; sys.path.insert(0, r'%s'); import hybrid; print('search=', hybrid.search.__module__, '| lex_overlap=', hasattr(hybrid, 'lex_overlap'))" % V3)

# 3) 按绝对路径加载壳（sys.path 里没有 v3）——最刁的拉法
spec = importlib.util.spec_from_file_location("hybrid_shell", os.path.join(V3, "hybrid.py"))
m = importlib.util.module_from_spec(spec)
sys.path[:] = [p for p in sys.path if os.path.abspath(p or ".") != os.path.abspath(V3)]
try:
    spec.loader.exec_module(m)
    print("[按绝对路径加载壳，sys.path 无 v3] 成了：search=", getattr(m, "search", None))
except Exception as e:
    print("[按绝对路径加载壳，sys.path 无 v3] 炸了：%s: %s" % (type(e).__name__, e))

# 4) 按绝对路径当脚本跑（老 hybrid 有命令行，新壳没有）
跑("按绝对路径当脚本跑", T, "import runpy; runpy.run_path(r'%s', run_name='__main__')" % os.path.join(V3, "hybrid.py"))

# 5) 壳里到底露了什么名字
跑("壳的公开名字", V3,
   "import sys; sys.path.insert(0, r'%s'); import hybrid; n=[x for x in dir(hybrid) if not x.startswith('_')]; print(len(n), 'search' in n, 'lex_overlap' in n, 'main' in n)" % V3)
