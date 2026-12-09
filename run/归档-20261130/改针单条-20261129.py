# -*- coding: utf-8 -*-
"""把清单里「针单与针单收账」那条改成 2026-11-29 17:00 查明的真相，并勾掉。

真相（来源：只读调查，宿主 v3\\run\\模块\\落针\\__init__.py 与 host\\context-watch.js）：
- 针单.jsonl：模型手写。每次压缩交接，模型现写一个一次性脚本（run\\收轴-*.py、run\\收这段-*.py 之类）
  追加一行；程序只读（落针.落单 的 _读行们 逐行读）。
- 针单-收.jsonl：程序写。落针.落单 的 _记收 追加，触发点是压缩前插件调 `落针 --单 --建格`
  （host\\context-watch.js:2515）。
所以「程序既不写也不读」这句是错的；真正的问题是「写针单这件事每次靠现写脚本」——散件就是这么长出来的。
"""
import io
import json
import os
import shutil
import time

_SW = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
路 = os.path.join(_SW, "state", "任务清单.json")
现在 = "2026-11-29 17:00"

with io.open(路, encoding="utf-8") as f:
    账 = json.load(f)

戳 = time.strftime("%Y%m%d-%H%M%S")
备 = os.path.join(_SW, "backups", "任务清单-针单改前-%s.json" % 戳)
shutil.copy2(路, 备)

改了 = 0
for 条 in 账["条们"]:
    if "针单与针单收账" in 条.get("内容", ""):
        条["状态"] = "completed"
        条["更新于"] = 现在
        条["内容"] = (
            "针单与针单收账——2026-11-29 17:00 查清，原「程序既不写也不读」是错的。"
            "`针单.jsonl`（55 行）是模型手写：每次压缩交接现写一个一次性脚本追加一行"
            "（`run\\收轴-20261129.py`、`run\\收这段-20261129-1634.py` 等，最新 16:34:40），"
            "程序只读（`模块\\落针.落单` 的 `_读行们`）。"
            "`针单-收.jsonl`（512 行）是程序写：`落针._记收` 追加，触发点是插件压缩前调 "
            "`落针 --单 --建格`（`host\\context-watch.js:2515`）。"
            "留下的真问题换到散件那条：写针单每次靠现写脚本，散件就是这么长出来的。")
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
