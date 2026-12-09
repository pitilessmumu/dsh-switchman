# -*- coding: utf-8 -*-
"""压缩前补这一段：把 20:44:23 那一行整行重写，并在接力顶部插一块三行。只改这两处。"""
import io
import os

根 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
段路 = os.path.join(根, ".dsh-switchman", "axis-work", "segments", "2026-11-12.md")
接力路 = os.path.join(根, "记忆", "接力.md")

新行 = (
    "- O 20:44:23-23:29 [aef2fa70] "
    "做了什么：压缩醒来先自检再日审（抽 11-04 三根全绿）；把 run\\axis-at-compact.py 整份搬进 模块\\写轴\\轴本体.py"
    "（实现没改，只把话收回来交给 main 说，去掉 __main__），模块加 跑/刷/查/落/欠/标缺，main 的写轴现在认 "
    "sanitize/check/land/debt/mark-missing，退 0/1/2 原样带出；五路夹具对照老新一致（check、mark-missing 逐字同，"
    "sanitize、land、debt 盘上同、只有打印的秒差）；宿主 js 改成拉 main，木木重启后把老脚本的 __main__ 封掉"
    "（拉起什么都不做、退 0）；改 11-04 考卷（把 00:22-02:12 拆成 00:22-00:36:31 与 01:38:35-02:11:58，"
    "期望 段29/落针25/针眼34/欠10），抽屉验收 --破坏 五条全过；派只读侦察出了 v3 库依赖表"
    "（46 份：A17/B15/C14，最危险 抽屉、config、投递）；照表把 C 堆 14 份挪进 旧\\ 后又全部退回。"
    "｜聊了什么：木木问「轴为什么要重做」，答清是考卷过期不是轴错（轴按他 00:50 的断段规矩切了）；"
    "他确认搬得差不多，我说一个根一门进、还剩抽片没搬、六件库还住 run 下、三灯是死桩；"
    "他发 v3 根目录截图问那一堆散件是什么，分三堆讲明；他说「先把底下那层库收干净」；"
    "C 堆退回后他说「一天能判完的命中不该拿来赌」，认下这条口径。"
    "｜停在哪：v3 根 53 份一份没动（C 堆全退回、旧目录清空）；12 处字面命中没判是真用还是只记名字；"
    "config.py:91 / freshness.py:31 / db-build.py:36 三处按目录推路径的雷没修；抽片没搬。"
    "｜用量：~190k tokens"
)

行们 = io.open(段路, encoding="utf-8").read().splitlines()
改 = 0
for i, 行 in enumerate(行们):
    if 行.startswith("- O 20:44:23"):
        行们[i] = 新行
        改 += 1
if 改 != 1:
    raise SystemExit("这一段的行找到 %d 条，应当 1 条，停下不动手" % 改)
io.open(段路, "w", encoding="utf-8", newline="\n").write("\n".join(行们) + "\n")

块 = """## 压缩交接 — 2026-11-12 23:29
- 上一轮干了什么：压缩链那条入口收进主程序了——老 run\\axis-at-compact.py 整份搬成 模块\\写轴\\轴本体.py，main 的写轴认 sanitize/check/land/debt/mark-missing，宿主 js 改走 main，重启后把老脚本 __main__ 封了；另外改了 11-04 考卷（轴按断段规矩切成两段，判词跟着拆、期望数跟着加），抽屉验收 --破坏 五条全过。
- 哪儿没做完、卡在哪：v3 根还摊着 53 份散件。照依赖表把 C 堆 14 份挪进 旧\\ 之后回搜出 12 处字面命中（账.py、map-layers.py、点头页.py 这些把文件名写在清单里），判不出是真按路径拉还是只记名字，全部退回了。config.py:91 拿「目录名是不是 v3」判库、freshness.py:31、db-build.py:36 三处按上一级推路径，不修这三处谁先搬谁炸。注入链的「抽片」也还没搬。
- 接手怎么做：先修那三处推路径的雷（改成认文件位置，不认目录名），再拿 12 处命中逐个判「真用／只记名字」，判完才动 C 堆，搬一份验一次（main 清单 + 对应模块测试）。依赖表在 .dsh-switchman\\v3\\说明\\库依赖表-20261112.md，按行照单搬，别整目录一扫帚。

"""
旧 = io.open(接力路, encoding="utf-8").read()
io.open(接力路, "w", encoding="utf-8", newline="\n").write(块 + 旧)
print("段文件改 %d 行，现 %d 字节" % (改, os.path.getsize(段路)))
print("接力插入一块，现 %d 字节" % os.path.getsize(接力路))
