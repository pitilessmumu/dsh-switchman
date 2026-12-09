# -*- coding: utf-8 -*-
import os
import re
import sys
import json

sys.path.insert(0, os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run"))
from 共用.册 import 找相关  # noqa: E402

r = 找相关.search("智谱 输出 慢")
print("类型", type(r))
print("键", list(r.keys()) if isinstance(r, dict) else r)
if isinstance(r, dict):
    for k, v in r.items():
        if isinstance(v, list):
            print(k, "列表", len(v), "首项类型", type(v[0]).__name__ if v else "-")
        else:
            print(k, "=", str(v)[:120])
