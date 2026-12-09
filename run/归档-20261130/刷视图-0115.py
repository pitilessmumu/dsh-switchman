# -*- coding: utf-8 -*-
"""让模块自己把视图刷新一遍（视图是生成物、被监听程序占着，不能手改）。"""
import os, sys, json
sys.path.insert(0, os.getcwd())
from run.模块 import 写轴

r = 写轴.落(起="00:28:15", 会话="aef2fa70")
print(json.dumps({k: v for k, v in r.items() if k in ("写了", "码", "理由", "模式", "轴", "主轴", "视图", "行数")},
                 ensure_ascii=False, indent=1))
