import sys, os
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉
for 架 in range(1, 7):
    for 号, 名, 路 in 抽屉.各架格(架) if True else []:
        if "中文结构" in (名 or ""):
            print("格:", 架, 号, 名, 路)
            txt = open(路, encoding="utf-8").read()
            i = txt.find("抽屉：")
            print(txt[i:i+1500] if i >= 0 else "（没有抽屉那一段）")
