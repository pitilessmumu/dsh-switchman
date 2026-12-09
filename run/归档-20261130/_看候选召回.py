# coding: utf-8
"""候选筛的天花板：真值格在词面排序的前 k 个里能占几道（k=1/3/5/10/全柜）。

不调模型。用来说明「筛到 3 个」这件事本身的上限——模型再准，也不会超过这个召回。
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"),
                os.path.dirname(os.path.abspath(__file__))]

from 共用.册 import 定位, 咀嚼, 抽屉, 存储  # noqa: E402
from 模块 import 量具  # noqa: E402
import 分拣尺  # noqa: E402

题 = [(c["q"], c.get("锚")) for c in 量具.CASES if c.get("锚")]
已 = set(q for q, _ in 题)
for q, 锚 in [("任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗", "2f86d109-031"),
              ("我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
              ("我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046")]:
    if q not in 已:
        题.append((q, 锚))

柜账 = 抽屉.读()
con = 存储.connect()
cs = 定位.cells()
条们 = 定位._候选条目(cs)
print("候选池（柜里活着的、同名合并后）：%d 格" % len(条们))

计数 = {1: 0, 3: 0, 5: 0, 10: 0, 99: 0}
for q, 锚 in 题:
    真, _ = 分拣尺.真值(柜账, con, 锚)
    词 = 定位._实词(q, 咀嚼.嚼(q))
    打 = []
    for 条 in 条们:
        s = sum((3 if w in 条["head"] else 0) + (2 if w in 条["alias"] else 0) for w in 词)
        打.append((s, 条["head"]))
    打.sort(key=lambda x: -x[0])
    名 = [n for s, n in 打 if s > 0] or [n for s, n in 打]
    for k in 计数:
        if set(名[:k]) & 真:
            计数[k] += 1
    print("%-24s 真值 %-30s 前5 %s"
          % (q[:22], "／".join(sorted(真))[:28], "／".join(名[:5])[:40]))
con.close()
for k in (1, 3, 5, 10, 99):
    print("top%-3s 召回 %2d/%d" % (k if k != 99 else "全部", 计数[k], len(题)))
