# -*- coding: utf-8 -*-
"""新立一条待办：跨天页的尾巴没接上（2026-11-29 补轮时挖出来的洞）。"""
import io
import json
import os
import shutil
import time

_SW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
路 = os.path.join(_SW, "state", "任务清单.json")
现在 = "2026-11-29 17:32"

条 = {
    "内容": "跨天页的尾巴没接上：补轮时发现 2026-11-27 段 00:00-20:22、2026-11-29 段 00:15-00:46 "
            "这两段数不出轮，原因是它们的**起点都没有页**——对话落在前一张跨天页的尾部，"
            "`run\\轮次表.py` 按「段起点」认不到页。页的起止到段尾就断，下一段的起点落空。"
            "这是「页得真起止」那一环的缺口，不是缺轮。两条修法：(a) 跨天页往后补尾；"
            "(b) 轮次表改成按「段起点那一刻落在哪张页里」回退着找。哪条对还没定，"
            "但账要先立着——不然下次又当「数不出轮」糊过去。",
    "状态": "pending",
    "路径": "衔尾蛇 剪页 页起止 跨天",
    "更新于": 现在,
}

with io.open(路, encoding="utf-8") as f:
    账 = json.load(f)
戳 = time.strftime("%Y%m%d-%H%M%S")
备 = os.path.join(_SW, "backups", "任务清单-立跨天条前-%s.json" % 戳)
shutil.copy2(路, 备)

有 = any("跨天页的尾巴没接上" in x.get("内容", "") for x in 账["条们"])
if 有:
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
