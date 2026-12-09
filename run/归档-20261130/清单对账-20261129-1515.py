# -*- coding: utf-8 -*-
"""清单对账：这一夜真做完的勾掉，被推翻的也标清楚（不删，留证据）。"""
import datetime
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
TZ = datetime.timezone(datetime.timedelta(hours=8))
现在 = datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")

路 = os.path.join(".dsh-switchman", "state", "任务清单.json")
d = json.load(io.open(路, encoding="utf-8"))
条们 = d["条们"]

做完 = {
    "两段巨页等轴补完再切": "两张都切出来了：11-26 那张 43 小时的（对话 88796／思考 444469／接力 1070 字），11-28 那张跟着补轴一起切了。",
    "一趟模式": "已修（continue 改成 break 到收尾），真跑 9.8 秒退出 0，三段页全成。",
    "11-26 那张 43 小时的页还没切": "已切：记忆\\2026-11-26\\01.05-20.24，回填一次过，段表变「号 A 源 页」。",
    "日审并库清箱还没接线": "已接：`run\\日审-重建.py`，判旧用 查索引 那条，旧了才重建、换名成功才清箱；日审自测.py:70 该审时多打一行让人跑它。",
}
推翻 = {
    "起压迹看门狗": "已推翻（木木定：切页跟着刀走，由主程序叫，不养看门狗、不另起常驻进程）。",
    "异常路径下的并发": "已推翻（木木 2026-11-27 判：两个壳同时压缩根本不会出现，排号留作兜底就够）。",
}

for x in 条们:
    c = x.get("内容", "")
    for k, 注 in 做完.items():
        if c.startswith(k) or c[:12] == k[:12]:
            x["状态"] = "completed"
            x["内容"] = c.rstrip("。") + "。作废说明（2026-11-29）：" + 注
            x["更新于"] = 现在
            print("做完：", c[:26])
            break
    else:
        for k, 注 in 推翻.items():
            if c.startswith(k):
                x["状态"] = "completed"
                x["内容"] = c.rstrip("。") + "。" + 注
                x["更新于"] = 现在
                print("推翻：", c[:26])
                break

d["更新于"] = 现在
with io.open(路, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
未 = [x for x in 条们 if x.get("状态") != "completed"]
print("清单 %d 条，没做完 %d 条" % (len(条们), len(未)))
