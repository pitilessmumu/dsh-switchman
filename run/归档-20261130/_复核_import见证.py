# -*- coding: utf-8 -*-
"""复审用：import 见证——拉 册\\找相关 花多久、sys.modules 里有没有 onnxruntime / numpy、
数据库文件 mtime 动没动。只读。"""
import importlib
import os
import sys
import time

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V3 = os.path.join(根, "v3")
DB = os.path.join(根, "sandbox-v3", "index", "v3.db")
sys.path.insert(0, os.path.join(V3, "run"))
sys.path.insert(0, V3)
os.chdir(V3)


def 看(p):
    try:
        st = os.stat(p)
        return (st.st_size, st.st_mtime_ns)
    except OSError:
        return None


前 = 看(DB)
关 = [k for k in ("onnxruntime", "numpy", "sqlite3", "jieba", "torch") if k in sys.modules]
t0 = time.perf_counter()
import run.共用.册.找相关 as m  # noqa: E402
dt = time.perf_counter() - t0
后 = 看(DB)
新 = [k for k in ("onnxruntime", "numpy", "sqlite3", "jieba", "torch") if k in sys.modules]

print("import run.共用.册.找相关 用时 %.0f ms" % (dt * 1000))
print("import 前已在的:", 关)
print("import 后多出来的:", sorted(set(新) - set(关)))
print("onnxruntime 在 sys.modules:", "onnxruntime" in sys.modules)
print("DB 文件 stat 前:", 前, "后:", 后, "→", "没动" if 前 == 后 else "变了！")
print("模块 __file__:", m.__file__)
print("公开名字 sample:", [x for x in dir(m) if not x.startswith("_")][:12])

# 共用.清单() 条数（另一条路：主程序走的是 共用.调）
t1 = time.perf_counter()
import 共用  # noqa: E402
dt2 = time.perf_counter() - t1
清单 = 共用.清单()
print("import 共用 用时 %.0f ms；清单条数 %d" % (dt2 * 1000, len(清单)))
print("清单里有 找相关:", any((x.get("名") == "找相关") or ("找相关" in str(x)) for x in 清单) if isinstance(清单, list) else 清单)
print("import 共用 后 onnxruntime:", "onnxruntime" in sys.modules)
