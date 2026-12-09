# -*- coding: utf-8 -*-
import io

p = r'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\说明\咀嚼层收进屋-计划-20261112.md'

add = """
## 六、搬到这里了（2026-11-13 00:35 记）

册里现在 26 份 .py、31 个能调的名字；v3 根上 27 份 .py（原来 46）。已进册：切词、切句、段号索引、来源、自述、语义、影子、时间词、归属、存储、候选池、打分、扩问、推翻、计数问（计数问之后 freshness 正在搬）。

三份是脚本搬的，都留了 AST 对照（只在原文 / 只在新文 / 同名不同内容 三个集合）：推翻 376 行、计数问 167 行、存储 437 行。手写搬的是候选池、扩问、打分。

**路径册这一轮多了四个名字**：抽屉（记忆\\抽屉.md）、推翻表（v3\\supersede.json）、戳/锁/重建脚本（v3\\run 下那三样，待 freshness 落地时补齐）。规矩还是那条：别处一个字都不许拼路径，全问 路径.py。

**卡住的地方（重要，别再试一遍）**：hybrid 搬不动。它懒加载着 route.route / route.route_sect / route.piece、axis.tag、鸣铃.rings——三样都还在 v3 根上。所以 B 堆最后三份（hybrid、quiz、recall）全压在 route 身上。route 是那个 933 行的分派器，它长什么样决定了主程序长什么样，这件事必须先定，不能绕。

**下一步的两条路**（等木木定）：一是先把 route 收进 main\\，让 hybrid 的咬点变成「册里的邻居」；二是先搬那些不咬 route 的（quiz 也咬 hybrid，recall 咬 supersede 和 存储，recall 可能能先走）。
"""

with io.open(p, 'a', encoding='utf-8', newline='\n') as f:
    f.write(add)
print('追加完成')
