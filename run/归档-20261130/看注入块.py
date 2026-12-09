import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 模块 import 注入

r = 注入.组块(问="今天在做什么", 预算=1500)
文 = r.get("文") or r.get("块") or ""
if not 文:
    print("回执键：", sorted(r.keys()))
    for k in ("话", "说", "text"):
        if r.get(k):
            文 = str(r[k])
            break
print("长度 %d 字" % len(文))
print("--- 前 1200 字 ---")
print(文[:1200])
