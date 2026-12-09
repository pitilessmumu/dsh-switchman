# 卷表自检：每个锚在不在段表里、题面在不在、反向题几条（不跑检索，几秒钟）
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 模块 import 量具

表 = 量具._锚表()
坏 = []
for 名, 锚们 in 量具.卷们.items():
    print("%-4s %2d 题" % (名, len(锚们)))
    for a in 锚们:
        if a not in 表:
            坏.append((名, a, "不在段表"))
        if a not in 量具.题面集:
            坏.append((名, a, "没题面"))
        elif not 量具.题面集[a].strip():
            坏.append((名, a, "题面空"))
print("反向 %d 条，未来 %d 条" % (
    len([c for c in 量具.CASES if c.get("quiet")]),
    len([c for c in 量具.CASES if c.get("future")])))
for x in 坏:
    print("坏：", x)
print("自检完，坏 %d 处" % len(坏))
for a in ("933e0d52-027", "aef2fa70-9081", "aef2fa70-11258"):
    print(a, "→", 表.get(a))
