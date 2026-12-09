import sys, os
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 存储
con = 存储.connect()
for a in ("aef2fa70-12568","aef2fa70-12492"):
    r = con.execute("select anchor, page_key, length(text), substr(text,1,240) from segments where anchor=?", (a,)).fetchone()
    print(a, "|", r[1] if r else "无", "|", r[2] if r else "", "\n   ", (r[3] or "").replace("\n"," / ") if r else "")
con.close()
