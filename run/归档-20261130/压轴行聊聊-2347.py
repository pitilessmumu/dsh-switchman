# -*- coding: utf-8 -*-
"""把 23:29:08 那行的「聊了什么」压到 360 字以内（整行不重写，只换那一段）。"""
import io
import re

P = r".dsh-switchman\axis-work\segments\2026-11-12.md"
新 = ("木木连问四轮把咀嚼层的口径定死——B 堆那 15 份是所有屋下锅前的底料（轴爬时间、"
      "抽屉查对话都得先吃它），归库层、站主进程那一侧，但不许塞进 main.py（门后站的是库，"
      "把十几份倒进门里就是从「主程序空壳」翻到「主程序一坨」）；收进屋后屋里互相 import "
      "改问名字，不许再 sys.path.insert；切词是第一刀，切完才知道该叫哪一间，这条纠正了我"
      "「先定模块再嚼」。他问「B 堆是不是咀嚼层」「通用件是不是都成了引用」，我答成一半。")

with io.open(P, encoding="utf-8") as f:
    行们 = f.read().split("\n")

改 = 0
for i, 行 in enumerate(行们):
    if 行.startswith("- Q 23:29:08"):
        m = re.search(r"｜聊了什么：(.*?)｜停在哪：", 行)
        if not m:
            print("没找到那一段，行还是老样子")
            raise SystemExit(2)
        新行 = 行[:m.start(1)] + 新 + 行[m.end(1):]
        行们[i] = 新行
        改 = 1
        print("旧 %d 字 → 新 %d 字" % (len(m.group(1)), len(新)))
        break

if not 改:
    print("没有 23:29:08 那一行")
    raise SystemExit(3)

with io.open(P, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(行们))
print("写回，文件 %d 字节" % len(("\n".join(行们)).encode("utf-8")))
