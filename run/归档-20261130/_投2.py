import sys, os, secrets
from datetime import datetime
sys.path.insert(0, r".dsh-switchman\run")
import 轴模块 as M
根 = os.path.abspath(".")
台账 = os.path.join(根, ".dsh-switchman", "axis", "版本.jsonl")
print("台账在", os.path.isfile(台账))
已有, 上一 = M._版本记录(台账)
print("已有", len(已有), "上一", 上一)
for i in range(6):
    戳 = datetime.now().strftime("%Y%m%d-%H%M%S")
    号 = 戳 + "-" + secrets.token_hex(3)
    print(i, 号, "在已有" if 号 in 已有 else "", "同秒" if 上一 and 号[:15]==上一[:15] else "", "小于等于上一" if 上一 and 号<=上一 else "")
