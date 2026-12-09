# coding: utf-8
"""不改代码，只在内存里把「问物」那条正则补宽，看 17 道真题的「归谁」会不会变。

为什么想到这一步：分拣对账跑出来 5 道「门没开」，全是 归谁=找相关，
而裸判（强迫问抽屉）每道都命中 1 格 —— 说明它们本来就该是「认格」，
是分析器认不出「怎么办 / 干什么 / 怎么知道 / 用什么」这类问法。

只跑本地规则，不调模型、不查库，几秒钟的事。
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

import re  # noqa: E402

from 共用.册 import 咀嚼  # noqa: E402
from 模块 import 量具  # noqa: E402

补 = r"|怎么办|干什么|干啥|怎么知道|用什么|怎么弄|怎么搞|哪几份|哪一份|哪份|怎么整|怎么搞的"

题 = [(c["q"], c.get("锚") or "-") for c in 量具.CASES if c.get("锚")]
题 += [
    ("任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗", "2f86d109-031"),
    ("我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
    ("我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046"),
]
反向 = [c["q"] for c in 量具.CASES if c.get("quiet")]


def 归(q):
    x = 咀嚼.嚼(q)
    return [(咀嚼.分析(x).get("归谁") or []), 咀嚼.分析(x).get("依据") or ""]


print("=== 17 道真题：补正则前后的「归谁」 ===")
旧 = 咀嚼.RE_问物
变 = 0
表 = []
for i, (q, 锚) in enumerate(题, 1):
    a, _ = 归(q)
    咀嚼.RE_问物 = re.compile(旧.pattern + 补)
    b, 依 = 归(q)
    咀嚼.RE_问物 = 旧
    表.append((i, q, a, b, 依))
    if a != b:
        变 += 1
    print("%02d %-22s -> %-22s %s" % (i, "／".join(a) or "（定不出）", "／".join(b) or "（定不出）", q[:30]))
print("\n变了 %d 道 / 共 %d 道" % (变, len(题)))

print("\n=== 反向题：补正则后还归不归得了 ===（归成认格就是坏消息）")
for q in 反向:
    a, _ = 归(q)
    咀嚼.RE_问物 = re.compile(旧.pattern + 补)
    b, _ = 归(q)
    咀嚼.RE_问物 = 旧
    print("  %-16s -> %-16s %s" % ("／".join(a) or "（定不出）", "／".join(b) or "（定不出）", q[:36]))

出 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_补问物.txt")
with open(出, "w", encoding="utf-8") as f:
    for i, q, a, b, 依 in 表:
        f.write("%02d\t%s\t%s\t%s\t%s\n" % (i, q, "／".join(a), "／".join(b), 依))
print("\n表：%s" % 出)
