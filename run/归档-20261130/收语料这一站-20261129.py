# -*- coding: utf-8 -*-
"""语料这一站收尾：现场追一段、清单勾掉、把「要重启才生效」「暂存箱还没做」记成待办。"""
import datetime
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
TZ = datetime.timezone(datetime.timedelta(hours=8))
现在 = datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")

块 = """

## 2026-11-29 13:28 语料：断层补上了，钩子挂上了
- 昨晚派出去接语料那趟，子智能体半路断了，**一个字节都没改**（宿主文件时间戳还停在 11-27 21:11，没留下任何备份），所以要重做——中午重做的。
- 断层补上：只跑流水线「提料」「语料」两步（增量），提料 73.5 秒、语料 0.5 秒；提料报「真语料里的对话段 18852 段，最晚一段 2026-11-29 13:26:04」，语料报「合计 772 段，滤掉 13、门槛拦下 8」。语料 80 份，全部刷到最新。
- 钩子挂上：新写 `.dsh-switchman\\tools\\补语料.py`（只跑那两步，不碰索引库／语义／快照），宿主 `context-watch.js` 里加了一颗 `语料跟刀`（跟 切页跟刀 并列、各管各的锁、异步不 await、180 秒上限、找不到脚本就跳过），压缩成功分支里第 2701 行叫它。`node --check` 过，改前备份在 `backups\\context-watch.js.语料跟刀前-20261129.bak`。
- **要重启 DSH 才生效**：宿主插件是启动时读进去的。
- 还没做的是「暂存箱」那半：现在补完语料是直接写进 `origin\\corpus`，索引库要等日审重建才能搜到新段。木木定的「箱里的东西当天就能检索」还没接——那是检索那一头的事。
"""
p = os.path.join("记忆", "现场.md")
with io.open(p, "a", encoding="utf-8", newline="\n") as f:
    f.write(块)
print("现场追完", os.path.getsize(p))

路 = os.path.join(".dsh-switchman", "state", "任务清单.json")
d = json.load(io.open(路, encoding="utf-8"))
条们 = d["条们"]
条们.append({"内容": "语料断层补上了、机械那半也挂上了（2026-11-29）：`tools\\补语料.py` 只跑提料+语料两步，"
                 "宿主压缩成功分支里加了 `语料跟刀`，node --check 过。语料 80 份刷到最新，最晚一段 11-29 13:26。"
                 "索引库／语义／快照留日审重建。",
                 "状态": "completed", "路径": ["记忆检索", "索引", "语料"], "更新于": 现在})
条们.append({"内容": "宿主插件改完要**重启 DSH 才生效**（`context-watch.js` 是启动时读的）："
                 "加的那颗 `语料跟刀` 在 2701 行，重启后下一次压缩刀落才会真跑。",
                 "状态": "pending", "路径": ["衔尾蛇", "常驻"], "更新于": 现在})
条们.append({"内容": "暂存箱那半还没做：木木定的「刀落只垒箱、箱里的段当天就能被检索到、日审才重建」——"
                 "现在补完语料是直接进 `origin\\corpus`，索引库不重建就搜不到新段。这是检索那一头的改造。",
                 "状态": "pending", "路径": ["记忆检索", "索引", "语料"], "更新于": 现在})
d["更新于"] = 现在
with io.open(路, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("清单 %d 条，没做完 %d 条" % (len(条们), sum(1 for x in 条们 if x.get("状态") != "completed")))
