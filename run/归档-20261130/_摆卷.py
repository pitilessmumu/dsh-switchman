import sys, os
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 模块 import 量具
案 = {c.get("锚"): c for c in 量具.CASES if c.get("锚")}
for 名 in ("通用", "抽屉", "全量"):
    print("【%s卷】%d 题" % (名, len(量具.卷们[名])))
    for a in 量具.卷们[名]:
        c = 案.get(a) or {}
        print("   - %s   （%s）  锚 %s" % (c.get("q"), c.get("note"), a))
print("【时间轴卷】%d 题（同一批事实，题面加上当时的时间）" % len(量具.带时间))
for a, q in 量具.带时间.items():
    print("   - %s" % q)
print("反向 %d 条：" % len([c for c in 量具.CASES if c.get("quiet")]))
for c in 量具.CASES:
    if c.get("quiet"):
        print("   - %s" % c["q"])
print("未来 %d 条（不计分）" % len([c for c in 量具.CASES if c.get("future")]))
