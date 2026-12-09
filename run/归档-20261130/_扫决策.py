import sys, io
sys.path.insert(0, r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3")
from run.共用.册 import 重建索引
结 = 重建索引.扫决策()
print("写回:", 结["表"])
print("文件:", 结["文件"], "条:", 结["条"])
t = io.open(结["表"], encoding="utf-8").read()
print("字节:", len(t.encode("utf-8")))
print("--- 头 12 行 ---")
for line in t.splitlines()[:12]:
    print(line)
