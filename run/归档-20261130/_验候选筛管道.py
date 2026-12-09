# coding: utf-8
"""验候选筛的管道（不花外呼额度）：筛出来的候选、真值在不在、prompt 大小、序号映射。

把 定位.外呼.chat 换成假回话「1. 1」，就能看出 route 有没有把筛选后的第 1 个格映射回锚点。
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 共用.册 import 定位, 咀嚼, 抽屉, 存储  # noqa: E402
from 模块 import 量具  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
print("全表 %d 格" % len(cs))
hit = 0
for i, (q, 锚) in enumerate(题, 1):
    真, _ = 分拣尺.真值(柜账, con, 锚)
    嚼过 = 咀嚼.嚼(q)
    候选 = 定位.筛候选(q, 嚼过=嚼过)
    名们 = [c["head"] for c in 候选]
    中 = bool(set(名们) & 真)
    hit += 1 if 中 else 0
    print("%02d 候%2d %-4s %s" % (i, len(候选), "中" if 中 else "空", "／".join(名们)[:90]))
    print("   真值 %s" % ("／".join(sorted(真)) or "（无）"))
con.close()
print("真值落在候选里：%d/%d" % (hit, len(题)))

# 假外呼：任何 prompt 都回「1. 1」，走 route(筛=True) 看锚点是不是候选表第一个
真外呼 = 定位.外呼.chat
定位.外呼.chat = lambda body, timeout=180, 告警=None, **kw: "1. 1"
try:
    q = 题[8][0]
    嚼过 = 咀嚼.嚼(q)
    候选 = 定位.筛候选(q, 嚼过=嚼过)
    r = 定位.route(q, 嚼过=嚼过, 筛=True, 告警=[])
    print("\n假外呼 route：候选首格 %s｜返回 %s｜外呼 %s"
          % (候选[0]["anchor"], r.get("cells"), r.get("外呼")))
    assert r.get("cells") == [候选[0]["anchor"]], "序号没映射回候选表"
    # 关着筛时，同样的假回话应落到全表第 1 格
    r0 = 定位.route(q, 嚼过=嚼过, 筛=False, 告警=[])
    print("关筛       route：返回 %s（全表第 1 格是 %s）" % (r0.get("cells"), cs[0]["anchor"]))
    assert r0.get("cells") == [cs[0]["anchor"]]
    print("管道 OK")
finally:
    定位.外呼.chat = 真外呼
