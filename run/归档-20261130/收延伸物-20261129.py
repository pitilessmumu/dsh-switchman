# -*- coding: utf-8 -*-
"""索引底下这批延伸物收尾：现场追一段、清单按判决重写。"""
import datetime
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
TZ = datetime.timezone(datetime.timedelta(hours=8))
现在 = datetime.datetime.now(TZ).strftime("%Y-%m-%d %H:%M")

块 = """

## 2026-11-29 15:45 索引底下那批延伸物：判完了
- **事标题补上生成点**：`共用\\册\\派生件.py` 的 `生成事表`，挂日审（`run\\日审-重建.py` 重建之后、清箱之前）。第一次跑更新 36 条（新增 30、接尾巴 6），覆盖到 2026-11-29；第二次 0 条、文件 sha 不变（幂等）。只追加，读表从条目右边的区间号取会话号，不信「会话 xxx」那行。
- **自述句补上生成点**：同册的 `生成自述`，补到 9,080 条。只补缺，手工改过的那两条一个字没动；≥200 字的长段才配，值是首句截取，不调模型、不编。
- **揪出真 bug**：`切词.RANGE_RE` 只认 2–3 位段号，可 `aef2fa70` 已有一万六千多段，四五位的尾巴写进事表会被截成 `166-165`，于是每跑一次就重复追加同一段尾巴。已改成认 1–6 位；坏尾巴从备份还原后重跑，现在读得出 193 条、最大止点 16,567。
- **针单不是死件**（上一轮我判错过）：`main.py` 的 `子_落单` 一直在读它、走 `模块\\落针.落单`；写的人是模型在压缩当口手写。错在上轮审计只扫了 `共用\\册`，没扫 `模块\\`。
- **子代理语料停机**：默认关，只有 `--生成子代理` 或 `ERXIA_SUBAGENT_CORPUS=1` 才写；生成逻辑一行没删（木木：可以生成、现在不需要、但不能没有）。产物 15 个文件 975,926 B 已备份后删。重生成：`python .dsh-switchman\\v3\\run\\共用\\册\\提料.py --生成子代理`。`subagent.db` 没删——它有现行读点（`存储.py:222`、`量具:345`），要动得先改那两处。
- **空壳两张旧产物**：`state\\空壳页.json`（103,443 B）、`reports\\空壳名单.md`（2,811 B）备份后删；现行等价物是 `空壳报告.py` → `work\\空壳报告-<天>.md`。备份在 `.dsh-switchman\\backups\\停机件-20261129\\`，原层级，可原样还原。
- **沙箱记忆柜判「留」**：木木 15:32 定「留着当关键节点快照／证物」；目录里放了 `这是快照-别删.md` 立牌，清单那条改判。
- 测试：写轴 603、段表 248、轴页 304、页领号 49、日审重建 26，全过。
"""
p = os.path.join("记忆", "现场.md")
with io.open(p, "a", encoding="utf-8", newline="\n") as f:
    f.write(块)
print("现场追完", os.path.getsize(p))

路 = os.path.join(".dsh-switchman", "state", "任务清单.json")
d = json.load(io.open(路, encoding="utf-8"))
条们 = d["条们"]
做完 = ["事标题 topics.md 停在 11-01", "自述句 selfdesc.json 停在 11-03",
        "子代理语料 953KB", "空壳页与空壳名单", "沙箱记忆柜白抄 1.1MB"]
for x in 条们:
    c = x.get("内容", "")
    for k in 做完:
        if c.startswith(k):
            x["状态"] = "completed"
            x["更新于"] = 现在
            print("勾掉：", c[:26])
条们.append({"内容": "两件小事等定：① `c19e910e` 事表覆盖到 82 段、语料只有 78 段——现在只跳过并每次日审报一句，"
                 "要先看那四段是语料真丢了（该留证据）还是事表写多了（该裁），再决定裁还是重切。"
                 "② 自述句九千多条是「首句截取」不是模型改写，长候选会多跑一遍重排、检索慢一点；"
                 "可选只给 ≥240 字段配，或全留。",
                 "状态": "pending", "路径": ["记忆检索", "索引", "语料"], "更新于": 现在})
d["更新于"] = 现在
with io.open(路, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
    f.write("\n")
print("清单 %d 条，没做完 %d 条" % (len(条们), sum(1 for x in 条们 if x.get("状态") != "completed")))
