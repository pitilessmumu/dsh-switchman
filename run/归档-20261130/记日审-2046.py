# -*- coding: utf-8 -*-
import os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,".dsh-switchman","v3"))
import 抽屉
r=抽屉.记日审([("2026-11-04 06:31","1.4"),("2026-11-04 22:09","2.6"),("2026-11-04 08:38","2.3")],"绿",账本=抽屉.账本路径())
print("记上：",r["行"])
