# -*- coding: utf-8 -*-
"""改完时间片/找相关/共用名字表之后，量具复跑：自查 + 考卷。"""
import sys

sys.path[:0] = [r'.dsh-switchman\v3\run', r'.dsh-switchman\v3\run\模块', r'.dsh-switchman\v3']
from 模块 import 量具

for 名, 函 in (("自查", 量具.自查), ("考卷", 量具.考卷)):
    r = 函([])
    文 = r if isinstance(r, str) else "\n".join(str(x) for x in (r or []))
    行 = [x for x in 文.splitlines() if x.strip()]
    print("\n===== %s（末 6 行）=====" % 名)
    print("\n".join(行[-6:]))
