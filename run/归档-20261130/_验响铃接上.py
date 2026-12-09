import os, sys
sys.path.insert(0, os.getcwd())
sys.path.insert(0, os.path.join(os.getcwd(), "run", "main"))
import main
响 = main._响铃()
print("_响铃() ->", 响)
from run import 共用
记 = []
r = 共用.调("找相关", "换壳的时候要注意什么", k=8, 响铃=lambda q, res: 记.append((q, type(res).__name__)))
print("注入的响铃被调了几次:", len(记), 记[:1])
