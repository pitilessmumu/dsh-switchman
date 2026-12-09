import os, sys, importlib.util
sys.path.insert(0, os.getcwd())
from run import 共用
路 = str(共用.调("要", "鸣铃.py"))
print("路:", 路)
spec = importlib.util.spec_from_file_location("鸣铃", 路)
m = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(m)
    print("加载: ok, rings =", getattr(m, "rings", None))
except Exception as e:
    print("加载失败:", type(e).__name__, e)
    d = os.path.dirname(路)
    sys.path.insert(0, d)
    try:
        spec = importlib.util.spec_from_file_location("鸣铃", 路)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        print("补 sys.path 后加载: ok, rings =", getattr(m, "rings", None))
    except Exception as e2:
        print("还是失败:", type(e2).__name__, e2)
if getattr(m, "rings", None):
    try:
        r = m.rings("换壳的时候要注意什么", {"segs": [], "route": "闲话"})
        print("rings 跑通，回:", str(r)[:80])
    except Exception as e:
        print("rings 抛:", type(e).__name__, e)
