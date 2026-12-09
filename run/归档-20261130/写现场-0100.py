# -*- coding: utf-8 -*-
import io

p = r'C:\Users\user\Documents\deepseek-harness\default-workspace\记忆\现场.md'

add = """
## 00:38-01:00 · 先侦察，再切两刀：打标、定位

木木说「先把剩下那三份东西查清楚，然后去做去搬」。侦察（只读）结论跟原来的猜法不一样：

quiz 是量具（19 道固定题 + 死判据 + 跑分，自带命令行、全程 print），recall 是另一套检索实现（现算 BM25、argparse、会 sys.exit）——这两样进册就是错形状，册不许 print、不许退进程。recall 唯一要修的是一行 `import config`，而它整篇零处用到 config，纯属把工地根带进路径，删了就脱根。quiz 只调 recall，没有别人调它俩。

hybrid 才是真难：它咬 route 四回，其中 `route.piece(q, segs_ok=False)` 在 `_search_impl` 开头、是每次检索都走的正路，不是兜底。route 那 933 行的分派器被要的三样是两码事：route() 和 route_sect() 只回门牌/哪一节、不回段，是查坐标的工具（约 138 + 153 行）；piece() 242 行再拖 13 个私有 helper 约 437 行，它自己定 STRONG/WEAK 三档门槛、自己决定给轴给段还是闭嘴、自己写五种出口和 note——那是分派业务，不该塞进册。

第一刀（打标）：axis.tag 31 行搬进 `册\\轴标.py`，顺带 `册\\键.py`（key 里 parse/of_line 那一小截）。这一刀不是「为了将来搬」，是补一条已经破了的规矩——册\\存储.py 第 254 行就在反向 import 根上的 axis，出口每次检索都走它。现在册里 ast 级扫反向 import 命中 0 处。key.py 有六个调用方，没整份搬，`键.py` 是三样的抄本，会漂，等调用方收窄了整份搬走。

第二刀（定位）：`route()` + `route_sect()` 连 helper 搬进 `册\\定位.py`（375 行），route.py 从 933 行降到 597 行，piece 那一坨一个字节没动。证据是这批搬家最硬的一次：四句话（抽屉格 / 时间 / 常设节 / 杂问）改前改后逐键对齐，云那一路不一样的键 0 处；把外呼换写成死回话再跑，12 次外呼的 prompt sha1 逐条相同、结果 0 处不同，两份 json 字节级相同。踩了个坑：搬家脚本第一版漏拼 `_SECTS = None`，是冻结那一路立刻 NameError 抓出来的——模块级缓存这类漏，只有两样都真跑才抓得到。

验：清单 35 个名字（多 打标 / 认格 / 认节），考卷 33 条全过，写轴 0 条，注入退 0、30 行 2050 字跟改前逐行相同，`import route` 照常能导入。

剩下没动的：piece（分派业务，去向要定——进册等于把分派器塞进骨头）、hybrid 自己那 16 处 stderr print 和一句 sys.path.insert（形状问题，依赖清完也得改）、鸣铃（拖 34KB 的 reject.py，且 hybrid 那边本来就允许它坏，可以不搬）。
"""

with io.open(p, 'a', encoding='utf-8', newline='\n') as f:
    f.write(add)
print('追加完成')
