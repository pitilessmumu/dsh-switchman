# coding: utf-8
"""把 弯管.py / reject.py 里活口还在用的那几段，逐字抽进 册\\弯.py。

只做三件事：
  1. 按函数名把源码整段抠出来（ast 取行号，原文照抄，不重排、不改缩进）；
  2. 前后拼上 册 的头（docstring / 路径 / 常量）和尾（判弯、落排异、对外别名）；
  3. 落盘。抽不到名字就当场报，绝不悄悄少一段。
"""
import ast
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.abspath(os.path.join(HERE, "..", "v3"))
OUT = os.path.join(V3, "run", "共用", "册", "弯.py")

从弯管 = ["_ledger", "_receipt", "_daily_dir", "_clock_dir", "_same_sid", "_read_clock",
          "measure_span", "span_minutes", "judge_page",
          "_batch_ids", "next_batch_id", "batch_mark", "batch_slip",
          "downstream_receipt", "daily", "daily_sheet",
          "_玻璃路径", "玻璃映射"]
从reject = ["short", "_jsonl", "_day_of", "_start_of", "_sid_of_key", "_why_of",
            "_local", "_when", "for_day", "_axis_rows", "classify", "rows", "tally"]


def 抽(源, 名字们):
    src = io.open(源, "r", encoding="utf-8").read()
    lines = src.splitlines()
    tree = ast.parse(src)
    got = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name in 名字们:
            got[node.name] = "\n".join(lines[node.lineno - 1:node.end_lineno])
    缺 = [x for x in 名字们 if x not in got]
    if 缺:
        raise SystemExit("抽不到：%s（在 %s）" % ("、".join(缺), 源))
    return [got[x] for x in 名字们]


头 = u'''# coding: utf-8
"""弯：判弯与排异——坐标算不算得出、弯了的整批往哪儿落。

# DECISION: 判弯 / 落排异 从 工地\\pages.py 的 cut() 里原样搬进册 | when: 2026-11-13 | cause: 木木定「内核只在册里一份」；pages.py 归档，判弯/排异搬到这儿
# DECISION: 玻璃映射 / 读排异 / 数排异 从根上的 弯管.py / reject.py 搬进册 | when: 2026-11-13 | cause: 查看器 / 鸣铃 / 自查 这三个活口还在按老名字叫，活口一律改走 共用.调()，名字只留册里一份

判弯 = 弯管.judge_page（页键造不造得出、过夜段）+ span_minutes + 跨零点 >40 分钟那条分档；
落排异 = pages.cut() 里「弯了」那一段（三份原文 → 一个批号 → 五样登记 / 入库单 / 回执 / 日报）。
理由文案、字段形状、判据一个字都没改；只把 config.* 换成 路径.py 的数量（册里不许 import 根上的 config）。

根上的 弯管.py / reject.py 还在，没删：拆骨是另一刀的事，这一刀只保证 V3 活口一个都不走老名字。
"""
import datetime
import json
import os
import re
import sys

from . import 键 as K
from . import 路径


# 册里不许 import 根上的 config。搬过来的代码里写着 config.ROOT / config.WS / config.MEM / config.LAB，
# 给一个只读的小壳，值全部问 路径.py——「路径只问 册\\路径.py」那条规矩没破。
class _配置:
    ROOT = os.fspath(路径.场地())
    WS = os.fspath(路径.根())
    MEM = os.fspath(路径.记忆())
    LAB = os.fspath(路径.沙箱())


config = _配置

BATCH = os.path.join(config.ROOT, "state", "排异批次.jsonl")
# 给下游的那份回执（木木 2026-11-09 00:41 要的第三样）：一批一句，写在账本旁边。
# 下游读到 status=作废 / normal=false 就知道「这批没进正路」，不许当它已经入库。
RCPT = os.path.join(config.ROOT, "state", "排异回执.jsonl")
# 给人看的日报落在轴旁边，跟排异时间轴.py 那张视图同一家（工作区，不是沙箱记忆）。
DAILY_DIR = os.path.join(config.WS, "记忆", "轴", "排异")
KIND_IN = "入骨"
KIND_OUT = "排异"
KIND_UNK = "判不了"
# 一批里有哪几样产物。木木 2026-11-08 22:10：弯的一批不只是轴——时间轴、我问你答、
# 当时的思考、还有接力，**全都是弯的**，要一起塞进库。少一样就不算整批。
PRODUCTS = ("轴", "问", "答", "思考", "接力")

WHY_BENT = "弯管"          # 跨夜/时间往回走，整批进库，带原文
WHY_AXIS_GAP = "轴缝"       # 本该有会话坐标却算不出来（那 93 段），带原文
WHY_NO_START = "起点算不出"  # 兜底起点或无法兜底，不一定带原文
WHY_COVER = "覆盖冲突"       # 起点落在已占的那一段里
WHY_BOUND = "段界被占"       # 码 10
WHY_NOREC = "无记录"         # 码 11
WHY_KINDS = (WHY_BENT, WHY_AXIS_GAP, WHY_NO_START, WHY_COVER, WHY_BOUND, WHY_NOREC)
NEED_ORIGIN = (WHY_BENT, WHY_AXIS_GAP)

# 时长口径（木木 2026-11-09 06:13 定死，压过 6.6 的「不限时长」）：
# 一小时是报警线不是刀；>120 分钟才算过夜段、才判弯。零长不再判弯。
DUR_ALARM = 60
DUR_NIGHT = 120
# 断开阈值（木木 2026-11-12 00:50 定）：相邻两拍隔超过 60 分钟就算断开。
DUR_GAP = 60
# 钟索引：一天一个文件，只服务轴守卫（验段起止），别读原文。
CLOCK_DIR = os.path.join(config.WS, ".dsh-switchman", "state", "clock")
# 跨零点分档（木木 2026-11-11 06:40 定，压过 06:13 那条 60~120 例外）。
CROSS_LIMIT = 40
# 轴摘要的汉字上限（pages.py 里原来叫 DIGEST_LIMIT）。
DIGEST_LIMIT = 360

# ---------------------------------------------------------------- 排异账（reject.py 搬过来）
ITEM_BLOCK = "block"        # 拒绝
ITEM_SKIP = "land-skip"     # 认不到段、当场跳过（欠账）
ITEM_BENT = "bent"          # 排异批次账：弯了塞不进去的那些（五样整批入册）

KIND_REFUSE = "拒"
KIND_DEBT = "欠"
KIND_UNNOTED = "欠没记"
KIND_GATE = "闸"
KIND_BLANK = "空白"
KIND_BENT = "排异库"

_NO_TIME = 10 ** 9          # 起点认不出时排最后：不许冒充 00:00

CODE_FOLDER_TAKEN = 10
CODE_NO_RECORDS = 11

类别 = {"拒": KIND_REFUSE, "欠": KIND_DEBT, "欠没记": KIND_UNNOTED,
        "闸": KIND_GATE, "空白": KIND_BLANK, "排异库": KIND_BENT}
'''

尾 = u'''

# ---------------------------------------------------------------- 对外两个名字：判弯 / 落排异

def 判弯(天, 会话号, 段):
    """给天＋会话号＋段（"22:30-01:00"），回这一批的坐标算不算得出。

    这是 pages.cut() 里那道「入账前闸」原样搬过来的：先 judge_page 造键/量过夜段，
    再过跨零点那条分档（跨零点、总长 >40 分钟 → 整批进排异）。判据、文案、顺序都不动。

    回 {"键","键见过","弯","分钟","跨零点"}：
      键     —— 能摆进一天一轴就是页键；弯了给空串（老口径：弯了就没有坐标）
      键见过 —— 程序造出来的那个键，弯了也照实留给人看（别跟「有键」混成一句）
      弯     —— 弯的理由；没弯是空串
      分钟   —— 段长（钟索引量，读不到按钟面算）
      跨零点 —— 止点落在第二天
    """
    天 = str(天 or "").strip()
    段 = str(段 or "").strip()
    键见过, 弯 = judge_page(天, 会话号, 段)
    分钟 = span_minutes(段)
    p = 段.split("-", 1)
    跨零点 = False
    if len(p) == 2:
        m0, m1 = K.minute(p[0]), K.minute(p[1])
        跨零点 = bool(m0 is not None and m1 is not None and m1 < m0)
    if not 弯 and 跨零点 and 分钟 is not None and 分钟 > CROSS_LIMIT:
        弯 = ("跨零点长段：%s 这一段跨过零点、总长 %d 分钟，超过 %d 分钟——"
              "一天一轴摆不进它，整批进排异；轴上只留后半段摘要（锚点指向这一批）"
              % (段, 分钟, CROSS_LIMIT))
    return {"键": "" if 弯 else 键见过, "键见过": 键见过, "弯": 弯,
            "分钟": 分钟, "跨零点": 跨零点}


def 写新(路, 文本):
    """返回 'written' 或 'exists'。先写同目录临时文件，再原子占位，绝不覆盖。

    跟 pages.write_new 一个字不差地搬过来：只写不盖是真闸，不是客气话。
    """
    if os.path.exists(路):
        return 'exists'
    os.makedirs(os.path.dirname(os.path.abspath(路)), exist_ok=True)
    tmp = os.path.join(os.path.dirname(os.path.abspath(路)),
                       '.%s.tmp-%s' % (os.path.basename(路), os.getpid()))
    with open(tmp, 'w', encoding='utf-8', newline='\\n') as fh:
        fh.write(文本)
        fh.flush()
        os.fsync(fh.fileno())
    try:
        os.link(tmp, 路)
    except FileExistsError:
        os.unlink(tmp)
        return 'exists'
    except OSError:
        if os.path.exists(路):
            os.unlink(tmp)
            return 'exists'
        os.replace(tmp, 路)
        return 'written'
    else:
        os.unlink(tmp)
        return 'written'


_名 = {"dialogue": "对话", "think": "思考", "relay": "接力"}


def 落排异(三份, 批号, 信息):
    """弯了的整批落进排异库：三份原文 → 一个批号 → 五样登记 ＋ 入库单 ＋ 回执 ＋ 日报。

    跟 pages.cut() 里弯了那一段一字不差：正路一个字节都不写，三份原文逐字落进批目录，
    再出三样单据（木木 2026-11-09 00:41：记不住的规矩等于没有）。

    三份：{"dialogue": 文本, "think": 文本, "relay": 文本}（键名照 pages 的老叫法）
    批号：next_batch_id() 起的号，页层已经起好
    信息：{"day","span","sid","folder","dir","弯","axis_summary","axis_anchor",
           "axis_digest","axis_limit","axis_clipped","axis_digest_text"}
          dir 不给就按 记忆\\轴\\排异\\<批号> 推；axis_digest_text 给了才写轴摘要.md
    回：{"目录","三份","写了","入库单","回执","日报","记账","五样缺"}
    """
    信息 = dict(信息 or {})
    批号 = str(批号 or "")
    day = str(信息.get("day") or "")
    span = str(信息.get("span") or "")
    弯 = str(信息.get("弯") or 信息.get("why") or "")
    folder = str(信息.get("folder") or span.replace(":", "."))
    目录 = str(信息.get("dir") or "").strip() or os.path.join(
        str(config.MEM), "轴", "排异", 批号)
    信息["dir"] = 目录
    信息.setdefault("axis_limit", DIGEST_LIMIT)
    信息.setdefault("axis_clipped", False)
    信息.setdefault("axis_summary", "")
    信息.setdefault("axis_anchor", "")
    信息.setdefault("axis_digest", "")

    三份 = 三份 or {}
    文件, 写了 = {}, []
    for kind in ("dialogue", "think", "relay"):
        路 = os.path.join(目录, "%s-%s.md" % (folder, _名[kind]))
        文件[kind] = 路
        if 写新(路, str(三份.get(kind) or "")) == "written":
            写了.append(kind)
    if 信息.get("axis_digest_text"):
        摘要路 = os.path.join(目录, "轴摘要.md")
        if 写新(摘要路, str(信息["axis_digest_text"])):
            信息["axis_digest"] = 摘要路 if os.path.isfile(摘要路) else ""

    items = [{"role": r, "anchor": "%s#%s" % (批号, r)} for r in PRODUCTS]
    say = batch_mark(批号, items, 弯, info=信息)
    slip = batch_slip(批号, 弯, items, info=信息)
    receipt = downstream_receipt(批号, 弯, info=信息)
    sheet = daily_sheet(day)
    return {"目录": 目录, "三份": 文件, "写了": 写了,
            "入库单": slip, "回执": receipt, "日报": sheet,
            "记账": (say or {}).get("say", ""),
            "五样缺": list((say or {}).get("missing") or [])}


# ---------------------------------------------------------------- 活口要的两个读口（reject.py 的 rows / tally）

def 读排异(账, 欠=None):
    """把两份机器账读成一张表（reject.rows 原样搬过来）。"""
    return rows(账, 欠)


def 数排异(行们, 格子):
    """把一批缺了轴的格子分堆（reject.tally 原样搬过来）。"""
    return tally(行们, 格子)
'''


def 拼块(块们, 标题):
    out = ["", "", "# " + "=" * 68, "# " + 标题, "# " + "=" * 68, "", ""]
    out.append("\n\n\n".join(块们))
    return "\n".join(out)


正文 = (头 + 拼块(抽(os.path.join(V3, "弯管.py"), 从弯管), "从 弯管.py 搬来的（原文照抄）")
        + 拼块(抽(os.path.join(V3, "reject.py"), 从reject), "从 reject.py 搬来的（原文照抄）")
        + 尾)
io.open(OUT, "w", encoding="utf-8", newline="\n").write(正文)
print("写好 %s：%d 行" % (OUT, 正文.count("\n") + 1))
