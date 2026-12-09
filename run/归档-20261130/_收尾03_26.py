import io, os, re
家 = os.getcwd()
原话 = "不是我说你说你你这个抽题对不吧？这张问卷这个题出的就他妈很抽象，你知道吗？"
# ① 时间线（轴那一行）末尾补原话，一字不改
p = os.path.join(家, ".dsh-switchman", "axis-work", "segments", "2026-11-17.md")
t = io.open(p, encoding="utf-8").read()
行们 = t.split("\n")
改 = 0
for i, l in enumerate(行们):
    if l.startswith("- A 01:49-"):
        if 原话 in l:
            break
        行们[i] = l.rstrip() + "｜木木 03:25 原话（一字未改）：「%s」" % 原话
        改 += 1
if 改:
    io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(行们))
print("轴补原话：%d 行" % 改)

# ③ 交接文档五栏
h = os.path.join(家, ".dsh-switchman", "handover", "2026-11-16T17-50-06-385Z-aef2fa70.md")
s = io.open(h, encoding="utf-8").read()
新 = """- goal / objective in flight: C 阶段收尾——检索判法已按木木口径改成四份卷三把尺子，正拿他自己报的口语题验三条路；验完回头重读 WB 的 C 段回执，只报剩下解决不了的，然后上传。
- completed so far: 说法对照表落地（`共用\\册\\说法对照表.tsv`，首批 10 条，逐字核过）；扩问/找相关接上（抢在抽屉前、只放别叫法、重排 ≥0.90），旧三层考卷 9/14 → 13/14；量具按新口径重做（一题喂一次、四份卷分开记分）；四份卷题面递邮箱 `inbox\\二夏文档\\二夏-记忆考卷四份卷-20261117.txt`；木木亲口报了通用卷四道，逐字进现场；三条路实测跑完四道题。
- in progress: 通用卷四道 × 三条路的实测结果很差——抽屉对四问一格都没认下（route=None、格=[]）；两问被全量判成「时间轴」并 0 段返回；桌宠那条抽屉崩 AttributeError。两件都要动代码。
- next steps: ①查 `定位.route` 为什么对口语问法零认格；②查全量为何抢跑成时间轴并 0 段；③0.90 门槛重量分布（现在这个数是循环论证）；④专项卷题目等木木用嘴给，我不自己造句；⑤回 WB 的 C 段回执，再上传。
- files touched / key references: `模块\\量具\\__init__.py`（考卷重做、卷们/带时间/一次/段分/针分/轴分）、`共用\\册\\说法对照表.tsv`（新）、`共用\\册\\扩问.py`（_说法/说法备选/alts）、`共用\\册\\找相关.py`（说法表抢在抽屉前那道）、`记忆\\现场.md`（三段）、`记忆\\接力.md`（03:26 块）、`axis-work\\segments\\2026-11-17.md`（01:49-03:26 整行 + 原话）、`sandbox-v3\\state\\针单.jsonl`（23 行）、`.dsh-switchman\\run\\_通用卷三条路.py`。缺口：2026-11-17 仍无原文页目录，这一段未切。"""
s = re.sub(r"- goal / objective in flight:.*?(- files touched / key references:.*)", 新 + r"\n\1", s, flags=re.S)
if 新 not in s:
    s = s.split("## Task state")[0] + "## Task state (filled in by the agent right after the handover)\n\n" + 新 + "\n"
io.open(h, "w", encoding="utf-8").write(s)
print("交接文档五栏：%d 字节" % os.path.getsize(h))
