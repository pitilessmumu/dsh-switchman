# coding: utf-8
import sys
sys.path.insert(0, r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run")
from 共用.册 import 存储

con = 存储.connect()
rows = con.execute("SELECT anchor,length(text),substr(text,1,70) FROM segments WHERE sid='ac000005' ORDER BY anchor").fetchall()
for a, l, t in rows:
    print(a, l, repr(t))
con.close()
