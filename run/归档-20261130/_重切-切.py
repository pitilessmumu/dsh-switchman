# coding: utf-8
"""用册里这版内核，把 13 天的原文页重切到 tools\\_重切页\\<天>\\。只写临时根，不碰真页。
输出每天一行：天 几段 几页 问题数（问题明细另存 JSON）。
"""
import json
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))
import 共用  # noqa: E402

落盘根 = os.path.join(根, ".dsh-switchman", "tools", "_重切页")
天们 = ["2026-11-%02d" % i for i in range(1, 14)]
况 = {}

for 天 in 天们:
    try:
        得 = 共用.调("切一天", 天, 落盘=落盘根)
    except Exception as e:
        况[天] = {"异常": "%s: %s" % (type(e).__name__, e)}
        print("%s 切失败：%s: %s" % (天, type(e).__name__, e))
        continue
    况[天] = {
        "几段": 得["几段"],
        "切了几页": 得["切了几页"],
        "主轴写": 得["主轴写"],
        "主轴字": 得["主轴字"],
        "问题": 得["问题"],
        "段": [{"段": s["段"], "页数": s["页数"], "字": s["字"], "会话": s["会话"]} for s in 得["段"]],
    }
    print("%s 轴段=%d 页=%d 主轴=%s 问题=%d" % (天, 得["几段"], 得["切了几页"], 得["主轴写"], len(得["问题"])))
    for x in 得["问题"]:
        print("    问题：" + x)

os.makedirs(os.path.join(落盘根, "_比对"), exist_ok=True)
with open(os.path.join(落盘根, "_比对", "_切况.json"), "w", encoding="utf-8") as fh:
    json.dump(况, fh, ensure_ascii=False, indent=1)
print("done")
