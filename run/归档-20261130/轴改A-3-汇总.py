# coding: utf-8
"""把 11-21 那段跨天行的改动铺进汇总页（正本 轴.md），再刷工作区那份视图。

汇总页是派生件：正本（天文件）改了，汇总页和 记忆\\轴.md 还留着旧行就是两套。
这里只调现成的 写轴._铺主轴（把改好的那一行铺进 `## 2026-11-21` 那一节）和
写轴._刷视图（正本 → 视图），不手改任何 md。
用法：python 轴改A-3-汇总.py [--做]
"""
import io
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

from 共用.册 import 路径  # noqa: E402
from 模块 import 写轴 as 写轴册  # noqa: E402

天 = "2026-11-21"
会话 = "aef2fa70"
轴根 = os.path.join(str(路径.轴()), "正本")
天路 = os.path.join(轴根, "轴", 天 + ".md")
汇总路 = os.path.join(轴根, "轴.md")
视图路 = os.path.join(根, "记忆", "轴.md")


def 读行(p):
    return io.open(p, encoding="utf-8", newline="").read().splitlines()


行们 = 读行(天路)
命中 = [l for l in 行们 if l.startswith("- A 2026-11-20 22:02:22-2026-11-21 07:00:02 [%s] " % 会话)]
if len(命中) != 1:
    print("天正本里这一段不是恰好一行（%d 行），停" % len(命中))
    sys.exit(3)
新行 = 命中[0]


def 看(路):
    """看这份文件 11-21 那一节里，这个壳的轴行有几行、是不是那一行。"""
    行们 = 读行(路) if os.path.isfile(路) else []
    sec = -1
    for k, row in enumerate(行们):
        if row.strip() == "## " + 天:
            sec = k
            break
    本 = []
    if sec >= 0:
        for k in range(sec + 1, len(行们)):
            if 行们[k].startswith("## "):
                break
            if (行们[k].startswith("- B 03:13:50-06:59:02 [%s] " % 会话)
                    or 行们[k].startswith("- A 2026-11-20 22:02:22-2026-11-21 07:00:02 [%s] " % 会话)):
                本.append(行们[k])
    return 本


for 名, 路 in (("正本汇总", 汇总路), ("视图汇总", 视图路)):
    print("改前 %s：这一段 %d 行" % (名, len(看(路))))
    for l in 看(路):
        print("   " + l[:100])

真做 = "--做" in sys.argv
if 真做:
    写轴册._铺主轴(汇总路, 天, 新行, "03:13:50", 会话, "A")
    print("铺主轴：正本汇总 11-21 那节已铺")
    print("刷视图：" + str(写轴册._刷视图(轴根)))
else:
    print("干跑：没落盘")

print("=== 改后自证 ===")
for 名, 路 in (("正本汇总", 汇总路), ("视图汇总", 视图路)):
    本 = 看(路)
    print("%s：这一段 %d 行；跟天正本逐字同=%r" % (名, len(本), len(本) == 1 and 本[0] == 新行))
    for l in 本:
        print("   " + l[:120])
