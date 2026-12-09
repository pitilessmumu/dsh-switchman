# -*- coding: utf-8 -*-
"""验三处（加三处同病）路径雷已拆：编译 + 原地跑 + 假装搬进子目录再跑。"""
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path

V3 = Path(__file__).resolve().parent.parent / "v3"
PY = sys.executable
坏 = 0

for f in ("config.py", "freshness.py", "db-build.py", "find.py", "vec.py", "rerank.py"):
    try:
        py_compile.compile(str(V3 / f), doraise=True)
        print("编译过  %s" % f)
    except Exception as e:
        坏 += 1
        print("编译炸  %s  %s" % (f, e))


def 跑(标题, 目录, 代码):
    global 坏
    r = subprocess.run([PY, "-c", 代码], cwd=str(目录), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    out = (r.stdout or "").strip().splitlines()
    err = (r.stderr or "").strip().splitlines()
    if r.returncode != 0:
        坏 += 1
        print("%s  退 %d  %s" % (标题, r.returncode, (err or out or [""])[-1][:160]))
    else:
        print("%s  %s" % (标题, " | ".join(out[-3:])[:200]))


码 = ("import config,pathlib;"
      "print('工地根', config.工地根);"
      "print('RUN', config.RUN);"
      "print('DB', pathlib.Path(config.DB).name, pathlib.Path(config.DB).parent.name)")
跑("原地 config", V3, 码)

# 假装把 config.py 搬进 v3\临时验\深一层 —— 老写法 HERE.name == "v3" 会在这里炸
假 = V3 / "临时验" / "深一层"
try:
    if 假.exists():
        shutil.rmtree(假)
    假.mkdir(parents=True)
    shutil.copy2(str(V3 / "config.py"), str(假 / "config.py"))
    跑("搬深一层 config", 假, 码)
finally:
    shutil.rmtree(V3 / "临时验", ignore_errors=True)

跑("freshness 只看", V3, "import freshness as f;print('RUN', f.RUN);print('stale', f.stale()[0])")
跑("db-build 看家底", V3, "import db_build_probe" if False else
   "import runpy,sys;sys.argv=['db-build.py','--看家底'];runpy.run_path('db-build.py',run_name='__main__')")
print("坏了几处：%d" % 坏)
sys.exit(1 if 坏 else 0)
