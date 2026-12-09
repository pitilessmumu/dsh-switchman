import sys, os
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 存储
con = 存储.connect()
r = con.execute("select fname, line, page_key, substr(text,1,60) from segments where anchor=?", ("ac000005-016",)).fetchone()
print("fname:", r[0], "| line:", r[1], "| page:", r[2], "|", (r[3] or "").replace("\n"," "))
n = con.execute("select count(*) from segments where sid=?", ("ac000005",)).fetchone()[0]
print("ac000005 共", n, "段")
for x in con.execute("select anchor, line, substr(text,1,40) from segments where sid='ac000005' limit 3"):
    print("  ", x[0], x[1], (x[2] or "").replace("\n"," "))
con.close()
根 = os.path.join(".dsh-switchman", "sandbox-v3", "记忆", "抽屉")
print("\n抽屉树前两层：")
for d in sorted(os.listdir(根))[:12]:
    p = os.path.join(根, d)
    print("  ", d, "（目录）" if os.path.isdir(p) else "")
    if os.path.isdir(p):
        for f in sorted(os.listdir(p))[:8]:
            print("      ", f)
