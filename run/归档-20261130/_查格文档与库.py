import sys, os, json
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉, 存储
根 = 抽屉.文件夹根()
print("抽屉根:", 根)
for d, ds, fs in os.walk(根):
    for f in fs:
        if "中文结构" in f or "挂件" in f:
            p = os.path.join(d, f)
            print("文件:", p, os.path.getsize(p))
            t = open(p, encoding="utf-8").read()
            i = t.find("抽屉：")
            print("  有抽屉段:", i >= 0, "｜含 11-05 16:34:", "2026-11-05 16:34" in t)
            if i >= 0:
                print("  末尾几行:", " / ".join([x for x in t[i:].splitlines()[-4:]]))
con = 存储.connect()
r = con.execute("select anchor, page_key, length(text) from segments where anchor=?", ("ac000005-016",)).fetchone()
print("\n库里那条格文档段:", r)
if r:
    t2 = con.execute("select text from segments where anchor=?", ("ac000005-016",)).fetchone()[0]
    print("  库里含 11-05 16:34:", "2026-11-05 16:34" in (t2 or ""))
    print("  抽屉段尾部:", " / ".join((t2 or "").split("抽屉：")[-1].splitlines()[-4:]))
con.close()
