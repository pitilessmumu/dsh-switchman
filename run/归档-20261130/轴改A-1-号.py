# coding: utf-8
"""轴 2026-11-21 那一行：只把行首段号 B 改成 A。

起止、会话号、三栏正文一个字不动（键不变）。落盘只走 共用.调("写正本") 那一道
（门房 → 四格 → 位置 → 数量），先干跑、预检；--做 才真写。
退码：0 干了（干跑/写成都是 0）；3 预检没过、一个字没写；4 写正本入口拒。
"""
import io
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

import 共用  # noqa: E402
from 共用.册 import 路径, 轴门, 门房 as 门房册  # noqa: E402
from 模块 import 写轴 as 写轴册  # noqa: E402

天 = "2026-11-21"
会话 = "aef2fa70"
旧起 = "03:13:50"
旧止 = "06:59:02"
轴根 = os.path.join(str(路径.轴()), "正本")
路 = os.path.join(轴根, "轴", 天 + ".md")


def 读行(p):
    return io.open(p, encoding="utf-8", newline="").read().splitlines()


def 房钩(天_, 行们_):
    结 = 门房册.看(天_, 会话, 旧起, 旧止, 根=根)
    if not 结.get("进"):
        return False, "门房拒：%s" % (结.get("理由") or "没给理由")
    return True, "门房：%s" % (结.get("理由") or "进")


def 四格钩(天_, 行们_, 回执=None):
    if 回执:
        return False, list(行们_), "位置守卫点名要换号/换位：这一趟只改行首号，不替它换：%r" % (回执,)
    return True, list(行们_), "只改行首号，不新开段、不动起止"


行们 = 读行(路)
前 = "- B %s-%s [%s] " % (旧起, 旧止, 会话)
中 = [i for i, l in enumerate(行们) if l.startswith(前)]
if len(中) != 1:
    print("认到的行数 %d（%r），不猜，停" % (len(中), 中))
    sys.exit(3)
i = 中[0]
旧 = 行们[i]
新 = "- A " + 旧[4:]
if 新[4:] != 旧[4:] or not 新.startswith("- A %s-%s [%s] " % (旧起, 旧止, 会话)):
    print("换号拼出来的行不对，停：%r" % (新[:80],))
    sys.exit(3)
候选 = list(行们)
候选[i] = 新
print("要动的行（第 %d 行）：" % (i + 1))
print("  旧：" + 旧[:120])
print("  新：" + 新[:120])

许, 门后, 因 = 轴门.验金字塔(候选, list(行们), 天)
print("验金字塔：许=%r 因=%r 门后原样=%r" % (许, 因, list(门后) == 候选))
许2, 行号, 因2 = 轴门.查身份(候选, list(行们))
print("查身份：许=%r 行号=%r 因=%r" % (许2, 行号, 因2))
if not (许 and list(门后) == 候选 and 许2):
    print("预检没过，停，一个字不写")
    sys.exit(3)

if "--做" not in sys.argv:
    print("干跑：没落盘")
    sys.exit(0)

结果 = {}
码, 话 = 共用.调("写正本", 天, 候选,
                  缘由="轴改A：段号 B→A（起止、会话、三栏未动，键不动）",
                  轴根=轴根, 结果=结果, 门房=房钩, 四格=四格钩)
print("写正本：码 %d · %s" % (码, 话))
print("回执：%r" % (结果.get("回执"),))
if 码 != 0:
    sys.exit(4)
print("刷视图：" + str(写轴册._刷视图(轴根)))
后 = 读行(路)
命中 = [l for l in 后 if l.startswith("- A %s-%s [%s] " % (旧起, 旧止, 会话))]
print("回读命中 %d 行；前 120 字：%s" % (len(命中), 命中[0][:120] if 命中 else "（没有）"))
