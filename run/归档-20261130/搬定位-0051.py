# coding: utf-8
"""定位两样搬进册（route.py → 册\\定位.py）2026-11-13 00:5x

搬法：按 ast 拿函数/赋值的行范围，逐字切出来重拼，不手抄——手抄就一定有字差。
只改三类行：import、取路径（DB → 库路()，库路() = 路径.库当前()）、跨册 import 改成相对。
搬完自己核：AST 对比、册里不 print 到 stdout / 不 sys.exit / 不快照路径 / 不 import route。
"""
import ast
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
V3 = os.path.join(W, ".dsh-switchman", "v3")
册 = os.path.join(V3, "run", "共用", "册")
route_p = os.path.join(V3, "route.py")
hybrid_p = os.path.join(V3, "hybrid.py")
init_p = os.path.join(V3, "run", "共用", "__init__.py")
新_p = os.path.join(册, "定位.py")

函数单 = ["cells", "segs_in_dates", "_grid_text", "judge", "route",
          "sects", "_book_grid", "_pick_nums", "judge_book", "judge_sect",
          "_norm", "_sect_anchor", "route_sect"]
# _cells / _cells_mtime 跟着头一起搬（头里已经写好），不在 route.py 里切
赋值单 = ["_SECTS", "RE_ACT"]


def 读(p):
    return io.open(p, encoding="utf-8").read()


def 写(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)


# ── 一、先改头（改完再按 ast 切，行号才对得上）────────────────────────────
src = 读(route_p)
旧头 = '''import config
from run.共用.册 import 外呼  # 终判那句只问外呼册（全库只有它拿密钥、连外网）
WS = str(config.WS)
DB = str(config.DB)   # 2026-11-08：原来写死 WS/memory-lab/index/mem.db，不认 DB_INDEX

_cells = None
_cells_mtime = -1
'''
新头 = '''import config
WS = str(config.WS)
DB = str(config.DB)   # 2026-11-08：原来写死 WS/memory-lab/index/mem.db，不认 DB_INDEX

# DECISION: 认格 / 认节搬进册，这里只留 import | when: 2026-11-13 | cause: 定位是纯查询，册要能自己站稳
# 为什么连 cells / RE_ACT 一起导：这文件里还有别的业务在用它们（_names 的触发词、时间轨那条判词），
# 那些调用点一字没动，靠这两个名字还指得回册里。
from run.共用.册.定位 import route, route_sect, cells, RE_ACT
'''
assert 旧头 in src, "route.py 的头跟预期不一样"
src = src.replace(旧头, 新头)
assert "import os\nimport re" in src
src = src.replace("import os\nimport re", "import re")

# ── 二、按 ast 切块 ────────────────────────────────────────────────────
行们 = src.splitlines(True)
tree = ast.parse(src)
块, 范围 = {}, {}
for node in tree.body:
    if isinstance(node, ast.FunctionDef) and node.name in 函数单:
        块[node.name] = "".join(行们[node.lineno - 1:node.end_lineno])
        范围[node.name] = (node.lineno, node.end_lineno)
    elif isinstance(node, ast.Assign):
        for t in node.targets:
            if isinstance(t, ast.Name) and t.id in 赋值单:
                块[t.id] = "".join(行们[node.lineno - 1:node.end_lineno])
                范围[t.id] = (node.lineno, node.end_lineno)
少 = [n for n in 函数单 + 赋值单 if n not in 块]
assert not 少, "route.py 里没找到这些块：%s" % 少
print("切出 %d 块：%s" % (len(块), "、".join(块)))

# 取路径那几行：DB → 库路()；段号索引 的绝对 import → 相对
for k in 块:
    块[k] = 块[k].replace("os.path.getmtime(DB)", "os.path.getmtime(库路())")
    块[k] = 块[k].replace("sqlite3.connect(DB)", "sqlite3.connect(库路())")
    块[k] = 块[k].replace("from run.共用.册 import 段号索引", "from . import 段号索引")
assert "DB" not in "".join(块.values()), "还有 DB 没换"

# ── 三、拼 定位.py ─────────────────────────────────────────────────────
头 = '''# coding: utf-8
"""定位：先决定「问的是哪一格 / 哪段时间 / 常设哪一册哪一节」，再取内容。

设计（2026-11-02，智谱 + WB 定论 + 木木的双轨想法）：
  记亿不是 1623 段平铺的文本，是一批有边界的单位。
  一段记忆的位置 =（实体，时间）这个坐标点：
      实体轴 → 抽屉格（一件东西一行，格里有现行状态、变更史、别名行）
      时间轴 → 片（按时间切，一片一段时间）
  问题就是个带约束的坐标查询：
      只带实体 → 只走实体轴
      只带时间 → 只走时间轴
      两者都带 → 双轨，取交集（「昨天做这个球都出了哪些问题」= 球 × 昨天）
      交集为空 → 降级成单轴（实体轴优先），不硬凑

三条硬约束：
  一、影子块/别名只当「门牌」，不当答案；定位只产出单位，不产出来源。
  二、智谱不可用时**跳过终判**（不是停手，也不是自己编）：走本地粗筛的结果。
  三、空档要显式：那段时间没记录就说没记录，不许让时间轴看起来连续。

# DECISION: 认格 / 认节从 route.py 搬进册 | when: 2026-11-13 | cause: 这两样是纯查询，册得能自己站稳，不许反过来咬工地根上的 route
# DECISION: 库路径每次问 路径.库当前()，import 那一刻不算路径 | when: 2026-11-13 | cause: 册的规矩——import 不干活
两样都是纯查询：只回答「问的是哪儿」，不判「要不要出声」，也不吐段。
"""
import os
import re
import sqlite3
import sys

from . import 外呼, 路径  # 终判那句只问外呼册（全库只有它拿密钥、连外网）
from .时间词 import parse_time

_cells = None
_cells_mtime = -1


def 库路():
    """当前该读哪份库：跟 config.DB 同一条口径（DB_INDEX 优先），但每次问 路径。

    原来这是模块级 DB = str(config.DB)——import 那一刻就算路径，册里不许这么干。
    """
    return str(路径.库当前())
'''

段们 = [
    ("# ---------------------------------------------------------------- 格", "cells"),
    ("# ---------------------------------------------------------------- 时间轴", "segs_in_dates"),
    ("# ---------------------------------------------------------------- 大模型终判", "_grid_text"),
    (None, "judge"),
    ("# ---------------------------------------------------------------- 单条定位", "RE_ACT"),
    (None, "route"),
    ("# ------------------------------------------------- 第四级：常设四册（先判册，再判节）", "_SECTS"),
    (None, "sects"),
    (None, "_book_grid"),
    (None, "_pick_nums"),
    (None, "judge_book"),
    (None, "judge_sect"),
    (None, "_norm"),
    (None, "_sect_anchor"),
    (None, "route_sect"),
]
片 = [头.rstrip("\n")]
for 题, 名 in 段们:
    一 = 块[名].rstrip("\n")
    if 题:
        一 = 题 + "\n\n" + 一
    片.append(一)
正文 = "\n\n\n".join(片) + "\n"

# 自核（册的规矩）
t = ast.parse(正文)
for n in ast.walk(t):
    if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "print":
        assert any(k.arg == "file" for k in n.keywords), "册里有 print 没写 file=sys.stderr"
    if isinstance(n, ast.Attribute) and n.attr in ("exit", "_exit"):
        assert not (isinstance(n.value, ast.Name) and n.value.id == "sys"), "册里有 sys.exit"
assert "import route" not in 正文 and "from route" not in 正文, "册里反咬了 route"
for n in t.body:
    if isinstance(n, ast.Assign):
        assert all(isinstance(x, ast.Name) for x in n.targets), "模块级赋值形状不对"
        for v in ast.walk(n):
            if isinstance(v, ast.Call):
                assert isinstance(v.func, ast.Attribute) and v.func.attr == "compile", "import 那一刻就干活了"
写(新_p, 正文)
print("写 定位.py：%d 行" % 正文.count("\n"))

# ── 四、改 route.py：删掉搬走的块 ───────────────────────────────────────
删 = sorted(范围.values())
合并 = []
for a, b in 删:
    if 合并 and a <= 合并[-1][1] + 1:
        合并[-1] = (合并[-1][0], max(合并[-1][1], b))
    else:
        合并.append((a, b))
新合并 = []
for a, b in 合并:
    i = a - 1
    while i >= 1:
        s = 行们[i - 1].strip()
        if not s or s.startswith("#"):
            i -= 1
            continue
        break
    顶 = i + 1
    if 新合并:
        顶 = max(顶, 新合并[-1][1] + 1)
    新合并.append((顶, b))
留, i = [], 0
for a, b in 新合并:
    留.extend(行们[i:a - 1])
    i = b
留.extend(行们[i:])
新route = "".join(留)
原文行 = 读(route_p).count("\n")
新route = re.sub(r"\n{3,}", "\n\n\n", 新route).rstrip("\n") + "\n"
写(route_p, 新route)

t2 = ast.parse(新route)
还定义 = {n.name for n in t2.body if isinstance(n, ast.FunctionDef)}
重了 = 还定义 & set(函数单)
assert not 重了, "route.py 里还有重定义：%s" % 重了
assert "os." not in 新route, "route.py 还在用 os.，那 import os 不该删"
assert "from run.共用.册.定位 import route, route_sect, cells, RE_ACT" in 新route, "那句 import 不在"
assert "for c in cells():" in 新route and "RE_ACT.search" in 新route, "调用点没接上"
print("改 route.py：现在 %d 行（原 %d 行）" % (新route.count("\n"), 原文行))

# ── 五、hybrid.py 两处调用点 ───────────────────────────────────────────
s = 读(hybrid_p)
对 = [("    import route as routemod\n    rq = routemod.route(q)",
       "    from run.共用.册 import 定位 as routemod\n    rq = routemod.route(q)"),
      ("    import route as routemod\n    s = routemod.route_sect(q)",
       "    from run.共用.册 import 定位 as routemod\n    s = routemod.route_sect(q)")]
for 旧, 新 in 对:
    assert 旧 in s, "hybrid.py 里没找到：%r" % 旧
    s = s.replace(旧, 新)
写(hybrid_p, s)
print("改 hybrid.py：2 处 import route → 从册里拿定位")

# ── 六、共用\__init__.py 注册两个名字 ──────────────────────────────────
s = 读(init_p)
assert "索引新旧, 轴标)" in s
s = s.replace("索引新旧, 轴标)", "索引新旧, 轴标, 定位)")
锚 = '注册.记("打标", 轴标.tag, "给一段挂轴坐标（哪天、第几页、几点到几点），没坐标的不猜")\n'
assert 锚 in s
s = s.replace(锚, 锚 +
              '注册.记("认格", 定位.route, "这句话问的是哪一格，回抽屉格、日期、命中，不回段")\n'
              '注册.记("认节", 定位.route_sect, "这句话问的是常设哪一册哪一节，回册名与节，不回段")\n')
写(init_p, s)
print("改 共用/__init__.py：登记 认格 / 认节，册里多导一个 定位")
