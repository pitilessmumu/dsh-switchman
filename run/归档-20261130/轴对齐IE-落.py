# coding: utf-8
"""落地：把 2026-11-21 的 E、I 两行按页头抄起止（只换起止两格，号/会话/正文不动）。

走的还是程序现成的那条口：模块\写轴.抄页起止（切页「页后回填」用的同一个函数），
它内部走 共用.调("写正本") 那唯一入口（门房 → 四格 → 位置 → 数量），并顺手刷视图。
先在 轴对齐IE-看.py 里预演过：两行都认得到、位置守卫放行、正文与号都不变。
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "v3", "run")))
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from 模块 import 写轴

天 = "2026-11-21"
会话 = "aef2fa70"
TZ = datetime.timezone(datetime.timedelta(hours=8))

for 标签, 起, 止, 号 in (("E", "08:21:14", "08:37:46", "E"),
                          ("I", "12:14:55", "12:44:00", "I")):
    起毫 = int(datetime.datetime.strptime("%s %s" % (天, 起), "%Y-%m-%d %H:%M:%S")
              .replace(tzinfo=TZ).timestamp() * 1000)
    止毫 = int(datetime.datetime.strptime("%s %s" % (天, 止), "%Y-%m-%d %H:%M:%S")
              .replace(tzinfo=TZ).timestamp() * 1000)
    果 = 写轴.抄页起止(天, 起毫, 止毫, 会话, 段号=号)
    print("[%s] 码=%s 抄了=%s 起止 %s-%s → %s-%s 号=%s" % (
        标签, 果.get("码"), 果.get("抄了"), 果.get("旧起"), 果.get("旧止"),
        果.get("新起"), 果.get("新止"), 果.get("段号")))
    print("    理由：%s" % 果.get("理由"))
    print("    主轴：%s" % 果.get("主轴"))
    print("    备份：%s" % 果.get("备份"))
    print("    回执：%s" % 果.get("回执"))
    print("    新行前 80：%s" % (果.get("新行") or "")[:80])
