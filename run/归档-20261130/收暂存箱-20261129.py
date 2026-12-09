# -*- coding: utf-8 -*-
"""语料这一站收尾：现场追一段、清单勾掉暂存箱那几条、留下要走的事。"""
import datetime
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
TZ = datetime.timezone(datetime.timedelta(hours=8))
现在 = datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")

块 = """

## 2026-11-29 13:55 暂存箱做出来了
- 箱子：`共用\\册\\暂存箱.py`，库在 `sandbox-v3\\index\\staging.db`，跟主库同构（segments／seg_fts／seg_vocab／terms／meta）＋一张 `staging` 账；向量单独一份 `staging-emb.npz`。主库 `v3.db` 和 `emb.npz` 一个字节没动（mtime 还停在 11-27 20:26 / 20:32）。
- 读箱：检索查主库时也查箱，命中就自报「另有 N 段来自暂存箱、还没并进库：…；日审重建后才正式入册」，JSON 里带 `staged: true`。实测拿真段 3954db17-1085 问「语料那活的入口找到了」，那句话出来了。
- 刀落自动塞箱：不是第三颗钩子，是让已经在跑的 `tools\\补语料.py` 跑完后按「前后段锚点差集」把新段塞进箱（上限 50，幂等）。实测那次真跑 196.7 秒、入箱 2 段（1091、1092）。
- 日审并库清箱：`暂存箱.并完清箱(天=None)`，逐段查主库有没有这个 anchor，有就删箱里那条、没有就留着并报出来；`--并完清箱` 能手跑。**接线没做**：日审脚本还没调它。
- 超时改了：补语料实测 196 秒，宿主那条钩子的 180 秒上限会掐，已放到 300 秒（`context-watch.js`，node --check 过）。**这条要下次重启 DSH 才生效。**
- 测试：写轴 603、段表 248、轴页 304、页领号 49 全绿；箱里现在留着今天三段真数据等日审。
"""
p = os.path.join("记忆", "现场.md")
with io.open(p, "a", encoding="utf-8", newline="\n") as f:
    f.write(块)
print("现场追完", os.path.getsize(p))

路 = os.path.join(".dsh-switchman", "state", "任务清单.json")
d = json.load(io.open(路, encoding="utf-8"))
条们 = d["条们"]
for x in 条们:
    if x.get("内容", "").startswith("暂存箱那半还没做"):
        x["状态"] = "completed"
        x["更新于"] = 现在
        print("勾掉：暂存箱那半")
条们.append({"内容": "日审并库清箱还没接线：`暂存箱.并完清箱()` 已经能跑（手跑 `--并完清箱`），"
                 "但日审那条链没人调它。接的时候记住要在**换名成功之后**调，换名前查到的是临时库或旧库，"
                 "会把没并的当并了。",
                 "状态": "pending", "路径": ["记忆检索", "索引", "语料"], "更新于": 现在})
条们.append({"内容": "补语料一次 196 秒，宿主钩子原来 180 秒上限会掐，已改成 300 秒——**要下次重启 DSH 才生效**。"
                 "长远看提料要改成真增量（现在每次扫全部会话流），不然迟早还会撞上限。",
                 "状态": "pending", "路径": ["记忆检索", "索引", "语料"], "更新于": 现在})
d["更新于"] = 现在
with io.open(路, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("清单 %d 条，没做完 %d 条" % (len(条们), sum(1 for x in 条们 if x.get("状态") != "completed")))
