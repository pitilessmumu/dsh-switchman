# -*- coding: utf-8 -*-
"""补轮之后改一次清单：缺轮针那条按「补成 1 根、3 根卡在页缺口」改写。"""
import io
import json
import os
import shutil
import time

_SW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
路 = os.path.join(_SW, "state", "任务清单.json")
现在 = "2026-11-29 17:01"

with io.open(路, encoding="utf-8") as f:
    账 = json.load(f)

戳 = time.strftime("%Y%m%d-%H%M%S")
备 = os.path.join(_SW, "backups", "任务清单-补轮后-%s.json" % 戳)
shutil.copy2(路, 备)

新内容 = (
    "针上缺轮待补——2026-11-29 17:00 补了一轮，四根里成一根。"
    "① 2026-11-25 12:14-01:05：轮=66，写进柜了（回读确认，只有「轮」这一个字段变）。"
    "② 2026-11-26 00:01-01:04：柜里没有这根针，是①的重复账，跟着销。"
    "③ 2026-11-27 00:00-20:22、④ 2026-11-29 00:15-00:46：数不出——这两段的起点都没有页，"
    "对话落在前一张跨天页的尾巴上，`run\\轮次表.py` 按「段起点」认不到页。"
    "**卡点不是缺轮，是页在跨天尾这里没接上**：页的起止到了段尾就断，下一段起点落空。"
    "要补这两根，得先决定是给跨天页补尾（页得真起止那一环），还是让轮次表按「段起点那一刻落在哪张页里」回退着找。")

改了 = 0
for 条 in 账["条们"]:
    if "针上缺轮待补" in 条.get("内容", ""):
        条["内容"] = 新内容
        条["更新于"] = 现在
        条["状态"] = "pending"
        改了 += 1

账["更新于"] = 现在
计 = {}
for 条 in 账["条们"]:
    计[条["状态"]] = 计.get(条["状态"], 0) + 1
print("备份：", 备)
print("改了 %d 条；合计 %d 条：完成 %d / 在做 %d / 待办 %d"
      % (改了, len(账["条们"]), 计.get("completed", 0), 计.get("in_progress", 0), 计.get("pending", 0)))
if 改了:
    with io.open(路, "w", encoding="utf-8", newline="\n") as f:
        json.dump(账, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("已写回")
