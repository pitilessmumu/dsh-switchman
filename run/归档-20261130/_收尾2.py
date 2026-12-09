import io, os
家 = os.getcwd()
h = os.path.join(家, ".dsh-switchman", "handover", "2026-11-16T17-50-06-385Z-aef2fa70.md")
s = io.open(h, encoding="utf-8").read()
新 = "\n".join([
 "- goal / objective in flight: C 阶段收尾——检索判法已按木木口径改成四份卷三把尺子，正拿他自己报的口语题验三条路；验完回头重读 WB 的 C 段回执，只报剩下解决不了的，然后上传。",
 "- completed so far: 说法对照表落地（`共用/册/说法对照表.tsv`，首批 10 条，逐字核过）；扩问与找相关接上（抢在抽屉前、只放别叫法、重排 ≥0.90），旧三层考卷 9/14 → 13/14；量具按新口径重做（一题喂一次、四份卷分开记分）；四份卷题面递邮箱 `inbox/二夏文档/二夏-记忆考卷四份卷-20261117.txt`；木木亲口报了通用卷四道，逐字进现场；三条路实测跑完四道题。",
 "- in progress: 通用卷四道 × 三条路的结果很差——抽屉对四问一格都没认下（route=None、格=[]）；两问被全量判成「时间轴」并 0 段返回；桌宠那条抽屉崩 AttributeError。两件都要动代码。",
 "- next steps: ①查 `定位.route` 为什么对口语问法零认格；②查全量为何抢跑成时间轴并 0 段返回；③0.90 门槛重量分布（现在这个数是循环论证）；④专项卷题目等木木用嘴给，我不自己造句；⑤回 WB 的 C 段回执，再上传。",
 "- files touched / key references: `模块/量具/__init__.py`（考卷重做、卷们/带时间/_一次/_段分/_针分/_轴分）、`共用/册/说法对照表.tsv`（新）、`共用/册/扩问.py`（_说法/说法备选/alts）、`共用/册/找相关.py`（说法表抢在抽屉前那道）、`记忆/现场.md`（三段）、`记忆/接力.md`（03:26 块）、`axis-work/segments/2026-11-17.md`（01:49-03:26 整行＋他的原话）、`sandbox-v3/state/针单.jsonl`（23 行）、`.dsh-switchman/run/_通用卷三条路.py`。缺口：2026-11-17 仍无原文页目录，这一段未切。",
])
头 = s.split("## Task state")[0]
io.open(h, "w", encoding="utf-8").write(头 + "## Task state (filled in by the agent right after the handover)\n\n" + 新 + "\n")
print("交接文档 %d 字节" % os.path.getsize(h))
