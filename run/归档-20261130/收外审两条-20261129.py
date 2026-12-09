# -*- coding: utf-8 -*-
"""外审那两条收尾：现场追一段、清单勾两条。"""
import datetime
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
TZ = datetime.timezone(datetime.timedelta(hours=8))
现在 = datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")

块 = """

## 2026-11-29 16:05 外审那两条：核完、改完
- #13 压力板反向 import 属实。`共用\\__init__.py:234-239` 早就延迟注册了「快递员→送」「图书管理员→收」，把那两处换成 `共用.调(...)` 就行；改完 `压力板.py` 里 `from 模块` 零命中，`踩` 的参数与返回结构一字没动。新增 `测试_压力板.py` 23 项。
- #6 落针吞错属实，但外审那张表**说错了一处**：真静默的是 6 处（1 处柜写 + 5 处账写），它只数出 2 处账写，漏了 `_投` 格分散早返回、`改挂` 两处。柜写那处改成 `成=False`、带柜路径、不刷标签不踩板；五处账写失败一律并入 `说`（账是「以后催补轮」的备忘，针和轮已经写成，所以不拦送——这是我拍的，记一笔）。
- `改挂` 里那两处是超出外审清单的，同一种机制，一并按同一写法处理了。
- 测试：写轴 603、段表 248、轴页 304、页领号 49、日审重建 26、落针 516→548、压力板 23，全量 36 套 0 失败。
- 一条经验记下来：外面的结论是线索不是结论。它这次两条问题都真的，但那张表数错了静默处数；回原文一核才看得出来。
"""
p = os.path.join("记忆", "现场.md")
with io.open(p, "a", encoding="utf-8", newline="\n") as f:
    f.write(块)
print("现场追完", os.path.getsize(p))

路 = os.path.join(".dsh-switchman", "state", "任务清单.json")
d = json.load(io.open(路, encoding="utf-8"))
条们 = d["条们"]
for x in 条们:
    c = x.get("内容", "")
    if c.startswith("落针通电没攻"):
        x["状态"] = "completed"
        x["内容"] = c.rstrip("。") + "。2026-11-29 外审核出真静默 6 处（1 处柜写 + 5 处账写），已改：柜写失败成 False 不刷不踩，账写失败并入说；落针 516→548。"
        x["更新于"] = 现在
        print("勾掉：落针通电")
d["更新于"] = 现在
with io.open(路, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("清单 %d 条，没做完 %d 条" % (len(条们), sum(1 for x in 条们 if x.get("状态") != "completed")))
