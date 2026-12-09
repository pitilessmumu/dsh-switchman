import sys, os
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 抽屉, 存储
con = 存储.connect()
r = con.execute("select anchor, page_key, substr(text,1,120) from segments where anchor=?", ("aef2fa70-2642",)).fetchone()
print("段:", r[0], r[1]); print("  ", (r[2] or "").replace("\n"," / "))
con.close()
print("抽屉函数：")
print("  ", [x for x in dir(抽屉) if not x.startswith("_")])
