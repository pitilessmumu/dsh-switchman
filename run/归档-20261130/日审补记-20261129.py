# -*- coding: utf-8 -*-
"""补记 2026-11-29 的日审：上一次把参数名写错了（`选针` → 应为 `落的针`），账本没动。"""
import os
import sys

_SW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_SW, "v3", "run"))

from 共用.册 import 抽屉  # noqa: E402

回 = 抽屉.记日审(结果="绿", 落的针=[{"天": "2026-11-29", "段": "00:15-00:46",
                                "格": ["2.21"], "红绿": "绿", "红在哪": ""}])
print("日审记账：%s" % (回,))
