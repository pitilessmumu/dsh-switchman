# -*- coding: utf-8 -*-
"""往 记忆\现场.md 追：时间片搬完（piece 那坨）。"""
import os

P = r"C:\Users\user\Documents\deepseek-harness\default-workspace\记忆\现场.md"

块 = """

### 01:08-01:15（piece 那坨搬进册，成了 时间片）

子代理 e8150355 干的活：`route.py` 的 `piece()` 加 13 个 helper（约 437 行）搬成
`册\\时间片.py`（558 行），轴车道那三个函数从根 `axis.py` 搬成 `册\\轴窗.py`（106 行），
`route.py` 597→82 行，`axis.py` 290→221 行，`hybrid.py` 只动两行（`import route` 换成册里的
`时间片.piece`），名字表 35→36。

它查出来一件我原来不知道的事：`_axm` 在 route.py 里是函数体内 `import axis as _axm`（根上的
axis.py），跟 hybrid.py 里那个 `_axm`（= 册 轴标）同名不同物——所以搬 piece 必须同时把轴车道那三个
函数搬走，不然搬了也站不住。连库五处从 `config.DB` 换成 `路径.库当前()`，跟计数问/定位一个写法。

证据不是「跑通了」：动手前存了 18 条 × 2 种调法的基线，搬后逐键比 0 处不同；那 18 条压不到
「时间定位」那段，它又把手术前留底那份老 route.py 载进来跑 36 条 × 2 种调法，也是 0 处；
文本 diff 只剩连库 5 处、vec/rerank 名字 2 处、`_axm` 2 处，note 文案逐字没变。

我自己的抽查：`清单` 里「时间片」那行在位、两个新册件里没有 `import config` / `from run.` /
`import axis` / `import route`，行数跟报价一致（558 / 106 / 82 / 221 / 882）。

尾巴账（这轮没解开，别重复试）：`记忆\\轴\\<天>.md` 是只读视图，被监听程序占着——直接写会
PermissionError；`写轴.落 --start 00:28:15` 返回码 0 但视图一个字没变；`写轴 刷` 只打一句
SANITIZE。所以那份视图里那行欠账还印着 `[ ] 只有草稿没定稿`（正本 01:07:45 已经改成 `[x]`），
主轴照着视图抄，也跟着印。要修得从 轴模块 的结欠路走，不是改文本。
"""

with open(P, "a", encoding="utf-8", newline="\n") as f:
    f.write(块)
print("已追加", len(块), "字；现场.md 现在", os.path.getsize(P), "字节")
