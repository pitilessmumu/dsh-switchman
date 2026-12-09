# coding: utf-8
"""跨零点三段：各切一次（切段 + 切一天两条路都走），报出页、字数、问题。

落盘：
  ..\\tools\\_跨零点\\<天>\\<段>\\    ← 切段 这条路（任务要的那一份）
  ..\\tools\\_跨零点_切一天\\<天>\\  ← 切一天 这条路（验轴那条链，只切这一段）
"""
import json
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "v3", "run")))

import 共用

工具 = os.path.dirname(os.path.abspath(__file__))
三 = [
    ("2026-11-05", "2e39f144", "23:50", "00:31"),
    ("2026-11-06", "aef2fa70", "23:20", "00:15"),
    ("2026-11-07", "aef2fa70", "23:53", "00:13"),
]


def 报(标, 果):
    print("[%s] 段=%s 起=%s 止=%s 会话=%s 页=%s 记录=%s 对话条=%s 思考块=%s 问题=%s"
          % (标, 果.get("段名"), 果.get("起"), 果.get("止"), 果.get("会话"),
             果.get("切了几页", 0), 果.get("记录", "—"), 果.get("对话条", "—"),
             果.get("思考块", "—"), 果.get("问题")))
    for p in 果.get("页", []):
        print("      %s %s %d 字 %s" % (p["类"], p["写"], p["字"], p["文件"]))


for 天, 号, 起, 止 in 三:
    print("=" * 78)
    try:
        果 = 共用.调("切段", 天, 号, 起, 止, 落盘=os.path.join(工具, "_跨零点"))
        报("切段", 果)
    except Exception as e:
        print("[切段] 抛了 %s: %s" % (type(e).__name__, e))
    try:
        果 = 共用.调("切一天", 天, 会话号=号, 落盘=os.path.join(工具, "_跨零点_切一天"),
                     只这一段="%s-%s" % (起.replace(":", "."), 止.replace(":", ".")))
        报("切一天", {"段名": 果["段"][0]["段"] if 果["段"] else None, "页": 果["页"],
                     "切了几页": 果["切了几页"], "问题": 果["问题"],
                     "起": 果["段"][0]["起"] if 果["段"] else None,
                     "止": 果["段"][0]["止"] if 果["段"] else None,
                     "会话": 果["段"][0]["会话"] if 果["段"] else None,
                     "记录": None, "对话条": None, "思考块": None})
    except Exception as e:
        print("[切一天] 抛了 %s: %s" % (type(e).__name__, e))
