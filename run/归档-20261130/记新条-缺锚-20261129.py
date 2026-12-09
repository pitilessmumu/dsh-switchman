# -*- coding: utf-8 -*-
"""新立一条待办：只提物品、没提时间时的「缺锚」问题（2026-11-29 17:35 木木点出）。"""
import io
import json
import os
import shutil
import time

_SW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
路 = os.path.join(_SW, "state", "任务清单.json")
现在 = "2026-11-29 17:36"

条 = {
    "内容": "只提物品、没提时间 → 缺锚，检索会捞到很早的那次（木木 2026-11-29 17:35 点出："
            "「我前天聊某个东西，你找到 10 月 1 号的东西」）。根因不是搜得不准，是句子里没有时间词、"
            "没有锚可对，柜里同格的旧针平铺在一起比，而早先那次往往聊得更透、分更高，于是压过前天的。"
            "三层修法，从上往下做："
            "① **出口并列**（先做，不动打分/不动索引）：命中跨月多个候选时不许只报一个，"
            "要把「最近的」和「更早的那次」一起摆出来并问一句是哪次——正合「候选不是结论」。"
            "② **继承锚**：同一会话里前面提过时间，就把那个时间当锚带进这一轮（木木原话："
            "「我前面提到时间，你再拿时间来对一下」），现在没接上。"
            "③ **近因偏置**（最后做）：无时间词时按距今天数给候选衰减，但只许用于同分裁决，"
            "不许拿它改变相关性判断，否则「越新越像」会盖掉真正对的旧事。",
    "状态": "pending",
    "路径": "记忆检索 出口闸 缺锚",
    "更新于": 现在,
}

with io.open(路, encoding="utf-8") as f:
    账 = json.load(f)
戳 = time.strftime("%Y%m%d-%H%M%S")
备 = os.path.join(_SW, "backups", "任务清单-立缺锚条前-%s.json" % 戳)
shutil.copy2(路, 备)

if any("只提物品、没提时间" in x.get("内容", "") for x in 账["条们"]):
    print("已经有了，不加")
else:
    账["条们"].append(条)
    账["更新于"] = 现在
    with io.open(路, "w", encoding="utf-8", newline="\n") as f:
        json.dump(账, f, ensure_ascii=False, indent=2)
        f.write("\n")
计 = {}
for x in 账["条们"]:
    计[x["状态"]] = 计.get(x["状态"], 0) + 1
print("备份：", 备)
print("合计 %d 条：完成 %d / 在做 %d / 待办 %d"
      % (len(账["条们"]), 计.get("completed", 0), 计.get("in_progress", 0), 计.get("pending", 0)))
