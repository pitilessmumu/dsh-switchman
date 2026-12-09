# coding: utf-8
"""复现：跨零点段切不出来。原样打印 共用.调("切段", ...) 的返回或异常。"""
import json
import os
import sys
import traceback

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "v3", "run")))

import 共用

for 天, 段, 起, 止 in [
    ("2026-11-05", "2e39f144", "23:50", "00:31"),
    ("2026-11-06", "2e39f144", "23:20", "00:15"),
    ("2026-11-07", "2e39f144", "23:53", "00:13"),
]:
    print("=" * 70)
    print("调用 切段(%r, %r, %r, %r)" % (天, 段, 起, 止))
    try:
        果 = 共用.调("切段", 天, 段, 起, 止, 落盘=os.path.join(os.path.dirname(__file__), "_复现"))
        print(json.dumps(果, ensure_ascii=False, indent=1, default=str))
    except Exception as e:
        print("抛了：%s: %s" % (type(e).__name__, e))
        traceback.print_exc()
