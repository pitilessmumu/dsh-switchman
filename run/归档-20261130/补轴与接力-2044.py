# coding: utf-8
"""只改两处：轴里起点 12:26:04 那一行整行重写；接力顶部插一块。别的不碰。"""
import io
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
轴 = os.path.join(根, ".dsh-switchman", "axis-work", "segments", "2026-11-12.md")
接力 = os.path.join(根, "记忆", "接力.md")
桩 = "12:26:04"

新行 = (
    "- N 12:26:04-20:44:09 [aef2fa70] 做了什么：把四间模块收进 main——核页（595 行）、切页（719 行）、"
    "注入（709 行）、写轴（858 行），每间都有测试.py、跑出来全是「失败 0 条」，都由 main 一行直接调、"
    "结果由 main 说出口；main 现在管七间（欠答、摘原话、日审、核页、切页、注入、写轴）。接着把宿主 8 个"
    "「能直接拉起 python」的入口收到一个门：先把 15 份 js 整份备份到 E 盘（445778 字节、名字一一对上），"
    "再改 context-watch.js 与 routes.js 两份、其余 13 份哈希逐一相同，node --check 15 份全过；六条起进程"
    "改指 main（日审/注入/切页/核页/摘原话/欠答），轴与三灯两条留着不动。独立复审逐行比对参数个数、"
    "退出码判据、stdout 解析，判等价、判可重启。重启后验进场块 1648 字 / 4 秒 / 退 0、日审退 0；"
    "把老的 v3\\inject.py 改名退休（15 份 js 零处提它，两轮门下插件兜底告警一次没出，证明块是 main 给的）。"
    "｜聊了什么：木木 12:26 起把骨架定成一句「骨架就是时间轴」——咀嚼层、抽屉、股价都挂在同一条轴上，"
    "不许为哪一件另砌一套时间；抽屉归库不另立树。12:33 他问我为什么一定要迁就老喊法，把我问醒了："
    "老参数形状是旧树的接口，让 main 去学它就是旧树还在定规矩；改成名字由 main 定、js 来学 main 的说法，"
    "只有「摘原话吐 JSON」留给机器当数据口。12:32 他问「宿主那 15 份 js 你不能备份吗」——能，当场整份备份，"
    "所以后面才敢真改。｜停在哪：门 8 收到 3（main、axis-at-compact.py、lights.py）。剩两件要各搬一间："
    "轴要先补钟索引与 check/sanitize/land，三灯要先立一间；另外注入链的抽片没搬，接力片索引不再自动刷。"
    "｜用量：~180k tokens"
)

with io.open(轴, encoding="utf-8", newline="") as f:
    行们 = f.read().split("\n")

位 = [i for i, x in enumerate(行们) if x.startswith("- ") and 桩 in x]
if len(位) != 1:
    print("轴上起点含 %s 的行有 %d 条，没动" % (桩, len(位)))
else:
    行们[位[0]] = 新行
    with io.open(轴, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(行们))
    print("轴：第 %d 行已整行重写（现 %d 字节）" % (位[0] + 1, os.path.getsize(轴)))

块 = """## 压缩交接 — 2026-11-12 20:44

- 上一轮干了什么：把核页、切页、注入、写轴四间模块收进 main（各自测试「失败 0 条」），main 现在管七间；然后把宿主 8 个能直接拉起 python 的入口收到一个门——15 份 js 先整份备份到 E 盘，再改 context-watch.js 和 routes.js，六条起进程改指 main，node --check 全过，独立复审判等价、判可重启；重启后验进场块 1648 字退 0，并把老的 v3\\inject.py 改名退休（改名后两轮门插件兜底告警没出，证明确实走 main）。
- 哪儿没做完、卡在哪：门还是 3 个不是 1 个——`run\\axis-at-compact.py` 那条收不了，因为写轴模块没搬 check/sanitize/land 和钟索引，硬接会让放行闸每趟判缺轴；`run\\lights.py` 那条没有对应模块。另外注入链的「抽片」没搬，接力片索引不再自动刷。
- 接手怎么做：要收轴就单开一次活，把钟索引与 check/sanitize/land 搬进 `模块\\写轴`，再接 `main.py 写轴 查 <会话号>`；要收三灯先立一间模块；抽片也照这个路子搬一间。三件都不许绕过 main。

"""

with io.open(接力, encoding="utf-8", newline="") as f:
    接 = f.read()
if "压缩交接 — 2026-11-12 20:44" in 接:
    print("接力：已经有一块，没重复写")
else:
    with io.open(接力, "w", encoding="utf-8", newline="\n") as f:
        f.write(块 + 接)
    print("接力：顶部插了一块（现 %d 字节）" % os.path.getsize(接力))
