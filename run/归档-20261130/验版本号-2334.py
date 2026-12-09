# -*- coding: utf-8 -*-
"""验「同一秒不再靠随机后缀赌」：造一个同秒、后缀很大的上一号，看新号是不是顺着 +1。"""
import json
import os
import sys
import tempfile
from datetime import datetime

sys.path.insert(0, os.path.join(".dsh-switchman", "run"))
import 轴模块 as M

坏 = 0
成了 = 0
for 试 in range(6):
    d = tempfile.mkdtemp()
    台账 = os.path.join(d, "版本.jsonl")
    戳 = datetime.now().strftime("%Y%m%d-%H%M%S")
    上一 = 戳 + "-fd9e20"
    with open(台账, "w", encoding="utf-8") as f:
        f.write(json.dumps({"版本号": 上一}, ensure_ascii=False) + "\n")
    try:
        号 = M._取版本号(台账)
    except RuntimeError as e:
        坏 += 1
        print("第%d次 抛了：%s" % (试, e))
        continue
    if 号[:15] == 戳:
        成了 += 1
        if 号 != 戳 + "-fd9e21":
            坏 += 1
            print("第%d次 同秒但不是 +1：%s" % (试, 号))
        else:
            print("第%d次 同秒顺延：%s" % (试, 号))
    else:
        print("第%d次 跨秒了（也算对）：%s" % (试, 号))
    os.remove(台账)
    os.rmdir(d)

print("同秒顺延命中 %d 次，坏 %d 处" % (成了, 坏))
sys.exit(1 if 坏 else 0)
