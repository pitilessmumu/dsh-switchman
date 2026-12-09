# -*- coding: utf-8 -*-
"""勾掉 [27]「索引重建改到日审做一次」——今天收双路已经做掉了，别让清单上留个假的待办。"""
import io
import json
import os
import shutil
import time

_SW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
路 = os.path.join(_SW, "state", "任务清单.json")
现在 = "2026-11-29 17:31"

with io.open(路, encoding="utf-8") as f:
    账 = json.load(f)
戳 = time.strftime("%Y%m%d-%H%M%S")
备 = os.path.join(_SW, "backups", "任务清单-勾27前-%s.json" % 戳)
shutil.copy2(路, 备)

改了 = 0
for 条 in 账["条们"]:
    if "索引重建改到日审做一次" in 条.get("内容", ""):
        条["状态"] = "completed"
        条["更新于"] = 现在
        条["内容"] += (" ／ 2026-11-29 17:31 已做：`找相关._check_index_fresh` 默认只报「旧了」不再起重建，"
                       "人工要建走 `run\\日审-重建.py --手跑` 或带 DSH_ALLOW_REBUILD=1；桩测两条路都验过。")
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
