# -*- coding: utf-8 -*-
"""把表三（散件 462，四十个一组）和表四（注入块源码）倒进外审附件文档。"""
import importlib.util
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
根 = os.path.abspath(".")
脚本 = os.path.join(根, ".dsh-switchman", "run", "外审表-20261129.py")
文档 = os.path.join(根, "inbox", "夏沫", "二夏-外审附件-四张表-20261129.md")

spec = importlib.util.spec_from_file_location("外审表", 脚本)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

活 = m.活的py()
源们 = [(p, open(p, encoding="utf-8", errors="replace").read()) for p in 活]
名们 = [os.path.basename(p) for p in 活]
索引 = m.引用索引(源们, 名们)
散 = m.散件们()
print("散件", len(散), "类型", type(散[0]).__name__ if 散 else "-")


def 取(d, *键):
    if isinstance(d, str):
        return d
    for k in 键:
        if k in d:
            return d[k]
    return ""


def 首行(路):
    try:
        with io.open(路, encoding="utf-8", errors="replace") as f:
            for l in f:
                l = l.strip()
                if l and not l.startswith("#!"):
                    return l[:46]
    except OSError:
        pass
    return ""


行们 = []
for 件 in 散:
    路 = 取(件, "路", "路径", "path")
    名 = os.path.basename(路) if 路 else str(件)
    引 = m.查引用(名, 索引, m.相对(路)) if 路 else []
    行们.append((名, m.相对(路) if 路 else "", 首行(路), "被引用×%d" % len(引) if 引 else "没人引用"))

块 = ["\n---\n\n## 表三 · 散件 %d 个（四十个一组）\n" % len(行们),
      "\n前因：这些是册外面散着的一次性脚本，几年一件一件事攒下来的。\n"
      "现在：扫了每个文件「有没有被任何 py/js 引用过」。\n"
      "后果：没人引用的多半是现场记录或作废件，删起来风险小；被引用的是活的工具，动之前要看清谁在用。\n"
      "**要你回答**：按「活工具／一次性现场／该进备份」分三堆，理由各一句。\n"]
n = 0
for i in range(0, len(行们), 40):
    n += 1
    组 = 行们[i:i + 40]
    块.append("\n### 第 %d 组（%d–%d）\n" % (n, i + 1, i + len(组)))
    块.append("| 文件 | 目录 | 首行 | 引用 |")
    块.append("|---|---|---|---|")
    for 名, 目, 首, 引 in 组:
        块.append("| `%s` | %s | %s | %s |" % (名, 目.replace("|", "/"), 首.replace("|", "/"), 引))
    块.append("")

try:
    源 = m.组块源码()
except Exception as e:  # noqa: BLE001
    源 = "（取不到：%s: %s）" % (type(e).__name__, e)
块.append("\n---\n\n## 表四 · 注入块\n")
块.append("\n前因：新壳开工要拿一小段「上一段交接」的注入块，预算 1500 字；这块的规矩是**指路不搬运**——必读的四份让它自己去读。\n"
          "现在：下面是生成注入块的那个函数原文。\n"
          "后果：挂错站、或者把该指路的抄成正文，1500 字里一半会浪费在复述上。\n"
          "**要你回答**：这个函数产出的内容里，哪些属于「指路」（路径、哪份文件、看第几节）、哪些属于「搬运」（把内容抄进来）？搬运大概占多少字？\n")
块.append("\n```python\n%s\n```\n" % (源 if isinstance(源, str) else str(源)))

with io.open(文档, "a", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(块))
print("表三 %d 组、%d 行；表四源码 %d 字；文档现在 %d 字节" % (n, len(行们), len(str(源)), os.path.getsize(文档)))
