import sys, os
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
from 共用.册 import 抽屉, 定位, 存储
cs = 定位.cells()
con = 存储.开()
柜 = 抽屉.读()
格 = 柜.get("格") or []
print("柜 %d 格；ac000005 %d 条；柜针 %d 根" % (len(格), len(cs), len(柜.get("针") or [])))
# ac000005 每条下面有几段（按 segs 表里 parent/sid 关系数一下）
for i, c in enumerate(cs, 1):
    print("%02d %s" % (i, c["head"][:60]))
con.close()
