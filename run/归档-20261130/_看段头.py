import sys, os
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 存储
con = 存储.开()
for a in ("aef2fa70-2642", "aef2fa70-2621", "aef2fa70-2410"):
    r = con.execute("SELECT sid, kind, n, time, length(text), substr(text,1,90) FROM segments WHERE anchor=?", (a,)).fetchone()
    print(a, "| sid=%s kind=%s n=%s %s len=%s" % r[:5])
    print("    ", repr(r[5]))
print("-- 列定义 --")
print([c[1] for c in con.execute("PRAGMA table_info(segments)")])
r = con.execute("SELECT text FROM segments WHERE anchor='aef2fa70-2643'").fetchone()[0]
print("2643 全文头:", repr(r[:120]))
