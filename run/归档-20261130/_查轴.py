import os, sys
sys.path.insert(0, os.getcwd())
from run import 共用
print("模式:", 共用.调("模式"))
print("轴  :", 共用.调("轴"))
d = os.path.join(str(共用.调("轴")), "正本")
print("正本目录:", d, "在:", os.path.isdir(d))
if os.path.isdir(d):
    fs = sorted(os.listdir(d))
    print("份数:", len(fs))
    for f in fs[-2:]:
        p = os.path.join(d, f)
        with open(p, encoding="utf-8") as fh:
            ls = [x for x in fh.read().splitlines() if x.strip()]
        print("  ", f, os.path.getsize(p), "行数:", len(ls))
        print("    最后一行:", (ls[-1][:200] if ls else "(空)"))
