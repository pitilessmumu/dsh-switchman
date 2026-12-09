# -*- coding: utf-8 -*-
"""修一下上一步手滑：改述那条 for 循环把「一趟模式」误匹配到看门狗那条上了，把它尾巴切掉。"""
import json
import os
import datetime

TZ = datetime.timezone(datetime.timedelta(hours=8))
现在 = datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")
路 = os.path.join(".dsh-switchman", "state", "任务清单.json")
d = json.load(open(路, encoding="utf-8"))
for x in d["条们"]:
    c = x.get("内容", "")
    if c.startswith("起压迹看门狗") and "已改成 break" in c:
        x["内容"] = c.split("；2026-11-29")[0].rstrip("。") + "。"
        x["更新于"] = 现在
        print("修好：", x["内容"][-30:])
    elif c.startswith("一趟模式（") and "已改成 break" in c:
        print("这条对的：", c[-40:])
d["更新于"] = 现在
with open(路, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
