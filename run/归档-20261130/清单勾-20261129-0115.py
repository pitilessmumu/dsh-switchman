# -*- coding: utf-8 -*-
"""勾掉这一轮真做完的两条：切页跟刀（撤闸＋到点补）、±300 不生效那条疑点（认行的秒基准修了）。"""
import json
import os
import datetime

TZ = datetime.timezone(datetime.timedelta(hours=8))
现在 = datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")
路 = os.path.join(".dsh-switchman", "state", "任务清单.json")
d = json.load(open(路, encoding="utf-8"))
条们 = d["条们"]
勾 = ["切页跟刀：查到了", "没段号也没页头号时"]
for x in 条们:
    for k in 勾:
        if k in x.get("内容", ""):
            x["状态"] = "completed"
            x["更新于"] = 现在
            print("勾掉：", x["内容"][:34])
# 一趟模式那条补一句「已改，待复验」
for x in 条们:
    if "一趟模式" in x.get("内容", ""):
        x["内容"] = x["内容"].split("；2026-11-29 已改")[0].rstrip("。") + \
            "；2026-11-29 01:0x 已改成 break 到收尾，代码在、还没拿真故障复验。"
        x["更新于"] = 现在
        print("改述：", x["内容"][:34])
d["更新于"] = 现在
with open(路, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
未 = [x for x in 条们 if x.get("状态") != "completed"]
print("清单 %d 条；没做完 %d 条" % (len(条们), len(未)))
