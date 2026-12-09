# -*- coding: utf-8 -*-
"""压缩交接（第三轮）：轴补止加一行、接力那块换掉、针单加一根。"""
import io, json, os
根 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
轴 = os.path.join(根, ".dsh-switchman", "axis-work", "segments", "2026-11-17.md")
接力 = os.path.join(根, "记忆", "接力.md")
针单 = os.path.join(根, ".dsh-switchman", "sandbox-v3", "state", "针单.jsonl")

t = io.open(轴, encoding="utf-8").read()
t = t.replace("- A 01:29-01:37 [aef2fa70]", "- A 01:29-01:49 [aef2fa70]", 1)
新行 = ("- A 01:49-01:50 [aef2fa70] 做了什么：木木问 C 阶段还有多少要他点头的，一起数了一遍——真要他点头的只剩两件："
        "提料进方向单（流水线四步变五步，方向单里「7 步」那句会过时）、重审那条链的会话层接不接（要改宿主 js 并重启 DSH）；"
        "另有一件不是点头是要他回忆事实：20:22 到底放行没放行 AXIS_LANE 默认开，轴正本查不到，我不替他认。剩下的都不用他："
        "说法对照表、生僻词那四个（他 23:54 已说「随时补」，算批过）、未来题分类、五条空手，都是我自己能干。说完就压。\n")
if not t.endswith("\n"):
    t += "\n"
io.open(轴, "w", encoding="utf-8", newline="\n").write(t + 新行)

新块 = """## 压缩交接 — 2026-11-17 01:50

- 上一轮干了什么：把 C 阶段「还要木木点头的事项」数清了——只剩两件（提料进方向单、重审会话层接不接），外加一件要他回忆的事实（20:22 放行没放行 AXIS_LANE 默认开）；其余（说法对照表、生僻词四词、未来题分类、五条空手）我自己能干。
- 哪儿没做完、卡在哪：说法对照表一栏没画，五条空手没修，原文页这一段没切（2026-11-17 无页目录），照旧记欠。
- 接手怎么做：先建说法对照表（两栏：他说的 / 我起的；两类：错字 / 口音私语），第一批从五条空手的「原话说法」里摘；摘准再进表，进完重跑那五条。检索参数别动。

"""
t = io.open(接力, encoding="utf-8").read()
旧 = "## 压缩交接 — 2026-11-17 01:37"
i = t.find(旧)
if i >= 0:
    j = t.find("## ", i + 10)
    t = t[:i] + 新块 + (t[j:] if j > 0 else "")
else:
    t = 新块 + t
io.open(接力, "w", encoding="utf-8", newline="\n").write(t)

行 = {"天": "2026-11-17", "段": "01:49", "格们": [], "名": "",
      "说法": "C 阶段待点头项数清：只剩提料进方向单与重审会话层，另一件是 20:22 放行待回忆", "轮": None,
      "写于": "2026-11-17 01:50:00"}
with io.open(针单, "a", encoding="utf-8", newline="\n") as f:
    f.write(json.dumps(行, ensure_ascii=False) + "\n")

print("轴 %d 行 / 接力 %d 字节 / 针单 %d 行"
      % (len(io.open(轴, encoding="utf-8").read().splitlines()),
         os.path.getsize(接力),
         len(io.open(针单, encoding="utf-8").read().splitlines())))
