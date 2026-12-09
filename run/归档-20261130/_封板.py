# -*- coding: utf-8 -*-
import sys, json
sys.path[:0] = [r'.dsh-switchman\v3\run', r'.dsh-switchman\v3\run\模块', r'.dsh-switchman\v3']
from 模块 import 量具
r = 量具.封板([])
print(json.dumps(r, ensure_ascii=False, indent=1)[:4000])
