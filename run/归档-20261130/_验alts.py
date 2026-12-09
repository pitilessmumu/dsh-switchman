import sys, os
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 扩问
qs = ["会话原文是压缩的，怎么解开的", "桥跑一阵就不动了", "记忆索引库用什么存的", "木木说重启的时候我得先问什么", "加新功能之前先干什么", "命令提示窗口那个弹窗是谁起的"]
print("表里 %d 条" % len(扩问._说法()))
for q in qs:
    print("%-24s -> %s" % (q, list(扩问.alts(q, limit=2))))
