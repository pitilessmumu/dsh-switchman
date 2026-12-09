import sys, os, glob
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 路径, 存储
p = str(路径.库v3())
print("库:", p, os.path.getsize(p), "字节", "mtime", __import__("time").strftime("%H:%M:%S", __import__("time").localtime(os.path.getmtime(p))))
con = 存储.connect()
print("segments:", con.execute("select count(*) from segments").fetchone()[0])
con.close()
根 = ".dsh-switchman/sandbox-v3/记忆"
for d in sorted(os.listdir(根)):
    print(" 记忆/", d, "（目录）" if os.path.isdir(os.path.join(根,d)) else "")
