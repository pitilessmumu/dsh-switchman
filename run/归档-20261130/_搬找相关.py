# -*- coding: utf-8 -*-
"""把 v3\\hybrid.py 的副本改造成 run\\共用\\册\\找相关.py：逐处替换，每处断言只出现一次。

只做「搬家」该做的事：删 sys.path/打印、把懒加载挪到顶部、加「跳过」收集器、
响铃改成注入、删 main()。判定逻辑与文案一个字都不动。
"""
import io
import os

根 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(根, "v3", "run", "共用", "册", "找相关.py")
s = io.open(p, encoding="utf-8").read()
原长 = s.count("\n")

对 = []


def 换(名, 旧, 新, 次=1):
    对.append((名, 旧, 新, 次))


# ---------------------------------------------------------------- 一、头部
换("头部：删 sys.path/HERE/print 重配，import 收拢到顶", '''import os
from run.共用.册 import 切词, 存储, 候选池, 时间片  # 存储：db.py 搬进册了（2026-11-13），读库按名字拿
import sys, json
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
''', '''import os
import re

# 册里一律「从身边取」：原来散在函数里的懒加载，2026-11-13 全挪到这儿，写在脸上。
# 挪上来没丢的是兜底——函数里原来的 try/except 都还在，只是从「导入失败也算跳过」
# 变成了纯运行时的兜底（模型没装好 / 库读不了 / 登记表坏了…）。
from . import (切词, 存储, 候选池, 时间片, 计数问, 来源, 轴标, 打分,
               扩问, 推翻, 索引新旧, 自述, 语义, 定位)
''')

# ---------------------------------------------------------------- 二、文件头说明
换("docstring：用法改指主程序 + 写清搬进册改了什么", '''用法：python hybrid.py "要办的事" [--宽 8] [--关] [--json]
      --关 走回退的那套老逻辑（字面够硬只走字面）
"""''', '''用法（2026-11-13 起只有主程序这一个口）：
    python run\\main\\main.py 找相关 "要办的事" [--宽 8] [--关] [--json]
      --关 走回退的那套老逻辑（字面够硬只走字面）

搬进册时改的三处（判定逻辑与文案一字未动）：
  一、只 return 不 print：原来打到 stderr 的那些话改成带回来，见 search() 的「跳过」表。
      「步 + 跳过（错）」就是原来那句原话；不是这个句式的几条（索引新鲜度、册节定位判到、
      计数问没找准格子、推翻登记表…）把整句原话放在「错」里。
  二、不再 import 工地根上的 鸣铃.py：响铃改成调用方传进来的可调用
      （签名同 鸣铃.rings(q, res)），有就调、出错记一条进「跳过」，没传就跳过。
  三、不再动 sys.path、不再按 __file__ 算根：路径一律问 册\\路径.py。
"""''')

# ---------------------------------------------------------------- 三、常量里的 __import__
换("RE_NEGATE 用顶层 re", 'RE_NEGATE = __import__("re").compile(',
   'RE_NEGATE = re.compile(', 1)
换("RE_AXIS_ANCHOR 用顶层 re",
   'RE_AXIS_ANCHOR = __import__("re").compile(r"^\\d{4}-\\d{2}-\\d{2}-\\d+$")',
   'RE_AXIS_ANCHOR = re.compile(r"^\\d{4}-\\d{2}-\\d{2}-\\d+$")', 1)

# ---------------------------------------------------------------- 四、收集器
换("加 _记()：把「本来要打出去的话」带回去", '''def lex_overlap(q, text):''',
   '''def _记(跳过, 步, 错):
    """把一句「本来要打到 stderr 的话」带回去（册不许自己对外说话）。

    表项长这样：{"步": "带邻段", "错": "TypeError: ..."}——「步 + 跳过（错）」就是原来的原话；
    不是「跳过（…）」句式的那几条（索引新鲜度、册节定位判到…）把整句原话放进「错」。
    跳过=None（有人单独叫这些函数、不收集）就丢掉，绝不因为「没人收」而炸。
    """
    if 跳过 is not None:
        跳过.append({"步": 步, "错": 错})


def lex_overlap(q, text):''')

换("_alias_index 里多余的 import re", '''    import re
    db = 存储.connect()''', '''    db = 存储.connect()''')

# ---------------------------------------------------------------- 五、local_fallback
换("local_fallback 打分挪到顶部", '''    from run.共用.册 import 打分 as rk

    n, df = 存储.vocab()''', '''    n, df = 存储.vocab()''')
换("local_fallback 用 打分.rerank", '    scores = rk.rerank(q, [p[1] for p in picks])',
   '    scores = 打分.rerank(q, [p[1] for p in picks])')

# ---------------------------------------------------------------- 六、_search
换("_search 加 跳过", 'def _search(q, k=8, floor=VEC_FLOOR, vec_k=30, lex_strong=LEX_STRONG, rerank=RERANK_ON):',
   'def _search(q, k=8, floor=VEC_FLOOR, vec_k=30, lex_strong=LEX_STRONG, rerank=RERANK_ON,\n'
   '            跳过=None):')
换("_search 打分挪到顶部", '''            from run.共用.册 import 打分 as rk
            # 复制一份再改写分数：字面兜底时要拿回原来的 lex（同一批 dict 不能就地改）。
            segs = [dict(s) for s in segs]
            scores = rk.rerank(q, [s.get("text") or "" for s in segs])''',
   '''            # 复制一份再改写分数：字面兜底时要拿回原来的 lex（同一批 dict 不能就地改）。
            segs = [dict(s) for s in segs]
            scores = 打分.rerank(q, [s.get("text") or "" for s in segs])''')
换("_search 自述加分", '''            try:
                from run.共用.册 import 自述 as _sd
                _bonus = _sd.scores(q, [s.get("anchor") for s in segs])''',
   '''            try:
                _bonus = 自述.scores(q, [s.get("anchor") for s in segs])''')
换("_search 自述原文", '''                try:
                    from run.共用.册 import 自述 as _sd2
                    _d = (_sd2._load() or {}).get(top_seg.get("anchor"))''',
   '''                try:
                    _d = (自述._load() or {}).get(top_seg.get("anchor"))''')
换("_search 两处换说法兜底：导入挪走 + 打印变带回 + 递归带 跳过", '''                try:
                    from run.共用.册 import 扩问 as qexpand
                    for alt in qexpand.alts(q, limit=2):
                        r2 = _search(alt, k=k, floor=floor, vec_k=vec_k,
                                     lex_strong=lex_strong, rerank=rerank)
                        segs2 = (r2 or {}).get("segs") or []
                        top2 = max([float(x.get("rerank") or 0) for x in segs2] or [0])
                        if segs2 and top2 >= EXPAND_FLOOR:
                            return {"q": q, "route": "换说法兜底", "segs": segs2[:k],
                                    "via": alt, "events": events, "cand": len(segs),
                                    "vtop": vtop, "top2": round(top2, 3),
                                    "bottom": RERANK_FLOOR}
                except Exception as e:
                    print("换说法兜底跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''                try:
                    for alt in 扩问.alts(q, limit=2):
                        r2 = _search(alt, k=k, floor=floor, vec_k=vec_k,
                                     lex_strong=lex_strong, rerank=rerank, 跳过=跳过)
                        segs2 = (r2 or {}).get("segs") or []
                        top2 = max([float(x.get("rerank") or 0) for x in segs2] or [0])
                        if segs2 and top2 >= EXPAND_FLOOR:
                            return {"q": q, "route": "换说法兜底", "segs": segs2[:k],
                                    "via": alt, "events": events, "cand": len(segs),
                                    "vtop": vtop, "top2": round(top2, 3),
                                    "bottom": RERANK_FLOOR}
                except Exception as e:
                    _记(跳过, "换说法兜底", "%s: %s" % (type(e).__name__, e))''', 2)
换("_search 两处 _locate 带 跳过", '                _lo = _locate(q)',
   '                _lo = _locate(q, 跳过=跳过)', 2)

换("_search 回退支路的语义挪到顶部", '''        from run.共用.册 import 语义
        r = 语义.search(q, k=vec_k, floor=floor)''', '''        r = 语义.search(q, k=vec_k, floor=floor)''')

# ---------------------------------------------------------------- 七、_check_index_fresh
换("_check_index_fresh 加 跳过 + 四句打印变带回", '''def _check_index_fresh():''',
   '''def _check_index_fresh(跳过=None):''')
换("_check_index_fresh 主体", '''    try:
        from run.共用.册 import 索引新旧 as freshness
        is_old, newest, ts = freshness.stale()
        if not is_old:
            # 索引是新的，但旁检查（自检/代码注记）欠着——不隐身，也不挡检索（2026-11-05）。
            if getattr(freshness, "LAST_DEBT", ""):
                print("旁检查有欠账（%s）；索引本身是新的，明细见 run\\\\.code-hashes.log。"
                      % freshness.LAST_DEBT, file=sys.stderr)
            return
        state = freshness.rebuild_in_background()
        why = getattr(freshness, "LAST_WHY", "") or "戳比文件旧"
        if state == "not-authorized":
            print("索引过期了（%s）；后台重建默认不开，要重建请显式带 "
                  "DSH_ALLOW_REBUILD=1 人工跑。这次先用旧索引回答。" % why, file=sys.stderr)
            return
        print("索引过期了（%s），%s；这次先用旧索引回答。"
              % (why,
                 "后台已开始重建" if state == "started" else ("有一个重建正在跑" if state == "already-running" else "重建起不来")),
              file=sys.stderr)
    except Exception as e:
        print("新鲜度检查跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''    try:
        is_old, newest, ts = 索引新旧.stale()
        if not is_old:
            # 索引是新的，但旁检查（自检/代码注记）欠着——不隐身，也不挡检索（2026-11-05）。
            if getattr(索引新旧, "LAST_DEBT", ""):
                _记(跳过, "索引新鲜度",
                    "旁检查有欠账（%s）；索引本身是新的，明细见 run\\\\.code-hashes.log。"
                    % 索引新旧.LAST_DEBT)
            return
        state = 索引新旧.rebuild_in_background()
        why = getattr(索引新旧, "LAST_WHY", "") or "戳比文件旧"
        if state == "not-authorized":
            _记(跳过, "索引新鲜度",
                "索引过期了（%s）；后台重建默认不开，要重建请显式带 "
                "DSH_ALLOW_REBUILD=1 人工跑。这次先用旧索引回答。" % why)
            return
        _记(跳过, "索引新鲜度",
            "索引过期了（%s），%s；这次先用旧索引回答。"
            % (why,
               "后台已开始重建" if state == "started" else ("有一个重建正在跑" if state == "already-running" else "重建起不来")))
    except Exception as e:
        _记(跳过, "新鲜度检查", "%s: %s" % (type(e).__name__, e))''')

# ---------------------------------------------------------------- 八、_route_answer / _sect_answer / _locate
换("_route_answer 定位挪到顶部", '''    from run.共用.册 import 定位 as routemod
    rq = routemod.route(q)''', '''    rq = 定位.route(q)''')
换("_route_answer 打分挪到顶部", '''        try:
            from run.共用.册 import 打分 as _rk
            _sc = _rk.rerank(q, [(s.get("text") or "")[:240] for s in segs])''',
   '''        try:
            _sc = 打分.rerank(q, [(s.get("text") or "")[:240] for s in segs])''')
换("_sect_answer 加 跳过", 'def _sect_answer(q):', 'def _sect_answer(q, 跳过=None):')
换("_sect_answer 定位挪到顶部", '''    from run.共用.册 import 定位 as routemod
    s = routemod.route_sect(q)''', '''    s = 定位.route_sect(q)''')
换("_sect_answer 打分挪到顶部", '''    from run.共用.册 import 打分 as rrmod
    scores = rrmod.rerank(q, [s2["text"] for s2 in segs])''',
   '''    scores = 打分.rerank(q, [s2["text"] for s2 in segs])''')
换("_sect_answer 打印变带回", '''        print("册节定位判到「%s / %s」但重排最高只有 %.2f，当没命中、让给下一层"
              % (s["book"], "、".join(s["sects"]), max(scores or [0.0])), file=sys.stderr)''',
   '''        _记(跳过, "册节定位",
            "判到「%s / %s」但重排最高只有 %.2f，当没命中、让给下一层"
            % (s["book"], "、".join(s["sects"]), max(scores or [0.0])))''')
换("_locate 加 跳过", 'def _locate(q):', 'def _locate(q, 跳过=None):')
换("_locate 抽屉定位", '''    except Exception as e:
        print("抽屉定位跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''    except Exception as e:
        _记(跳过, "抽屉定位", "%s: %s" % (type(e).__name__, e))''')
换("_locate 时间片定位", '''    except Exception as e:
        print("时间片定位跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''    except Exception as e:
        _记(跳过, "时间片定位", "%s: %s" % (type(e).__name__, e))''')
换("_locate 册节定位", '''        try:
            r = _sect_answer(q)
            if r:
                return r
        except Exception as e:
            print("册节定位跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''        try:
            r = _sect_answer(q, 跳过=跳过)
            if r:
                return r
        except Exception as e:
            _记(跳过, "册节定位", "%s: %s" % (type(e).__name__, e))''')

# ---------------------------------------------------------------- 九、_search_impl
换("_search_impl 加 跳过",
   'def _search_impl(q, k=8, floor=VEC_FLOOR, vec_k=30, lex_strong=LEX_STRONG, rerank=RERANK_ON):',
   'def _search_impl(q, k=8, floor=VEC_FLOOR, vec_k=30, lex_strong=LEX_STRONG, rerank=RERANK_ON,\n'
   '                 跳过=None):')
换("_search_impl 新鲜度带 跳过", '    _check_index_fresh()', '    _check_index_fresh(跳过=跳过)')
换("_search_impl 计数问两处打印变带回", '''    try:
        from run.共用.册 import 计数问 as countq
        if countq.is_count(q):
            r = countq.answer(q)
            if r.get('segs'):
                return r
            print('计数问句没找准格子，退回普通检索（数要另核）', file=sys.stderr)
    except Exception as e:
        print('计数分诊跳过（%s: %s）' % (type(e).__name__, e), file=sys.stderr)''',
   '''    try:
        if 计数问.is_count(q):
            r = 计数问.answer(q)
            if r.get('segs'):
                return r
            _记(跳过, "计数问", "计数问句没找准格子，退回普通检索（数要另核）")
    except Exception as e:
        _记(跳过, "计数分诊", "%s: %s" % (type(e).__name__, e))''')
换("_search_impl 第三层优先位", '''    except Exception as e:
        print("第三层优先位跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''    except Exception as e:
        _记(跳过, "第三层优先位", "%s: %s" % (type(e).__name__, e))''')
换("_search_impl 调 _search/_drop_superseded 带 跳过", '''        res = _search(q, k=k, floor=floor, vec_k=vec_k, lex_strong=lex_strong, rerank=rerank)
    res = _drop_superseded(res)''',
   '''        res = _search(q, k=k, floor=floor, vec_k=vec_k, lex_strong=lex_strong, rerank=rerank,
                      跳过=跳过)
    res = _drop_superseded(res, 跳过=跳过)''')
换("_search_impl 带邻段", '''        except Exception as e:
            print("带邻段跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''        except Exception as e:
            _记(跳过, "带邻段", "%s: %s" % (type(e).__name__, e))''')
换("_search_impl 来源过滤", '''        try:
            from run.共用.册 import 来源
            if not 来源.allow_group():''',
   '''        try:
            if not 来源.allow_group():''')
换("_search_impl 来源过滤打印", '''        except Exception as e:
            print("来源过滤跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''        except Exception as e:
            _记(跳过, "来源过滤", "%s: %s" % (type(e).__name__, e))''')
换("_search_impl 轴坐标", '''        try:
            from run.共用.册 import 轴标 as _axm
            _axm.tag(res["segs"])
        except Exception as e:
            print("轴坐标解析跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)''',
   '''        try:
            轴标.tag(res["segs"])
        except Exception as e:
            _记(跳过, "轴坐标解析", "%s: %s" % (type(e).__name__, e))''')

# ---------------------------------------------------------------- 十、search 入口
换("search 加 响铃/跳过 + 说明", '''def search(q, k=8, floor=VEC_FLOOR, vec_k=30, lex_strong=LEX_STRONG, rerank=RERANK_ON):
    """对外入口（2026-11-08 加响铃）：先照旧跑 _search_impl，再喊排异库。''',
   '''def search(q, k=8, floor=VEC_FLOOR, vec_k=30, lex_strong=LEX_STRONG, rerank=RERANK_ON,
           响铃=None):
    """对外入口（2026-11-08 加响铃，2026-11-13 搬进册）：先照旧跑 _search_impl，再喊排异库。''')
换("search docstring 补搬进册那三句", '''      四、停报只有一种——那条轴标了已入骨才不响，不是「报过一次就停」。
    """''',
   '''      四、停报只有一种——那条轴标了已入骨才不响，不是「报过一次就停」。

    2026-11-13 搬进册：册里不许 import 工地根上的 鸣铃.py，响铃改成调用方传进来的可调用
    （签名同 鸣铃.rings(q, res)）：有就调，出错记一条进「跳过」，没传就跳过（生产那条注入
    不走这一层，只有 quiz 和 check-layer1 两个量具调它）。原来打到 stderr 的话全部改成
    带回来：`res["跳过"]` 是 [{"步": …, "错": …}, …]，文案一字未改。
    """''')
换("search 主体", '''    res = _search_impl(q, k=k, floor=floor, vec_k=vec_k, lex_strong=lex_strong, rerank=rerank)
    try:
        import 鸣铃 as _bell
        _bell.rings(q, res)
    except Exception as e:              # noqa: BLE001 —— 响铃坏了不许把检索带崩
        print("响铃跳过（%s: %s）" % (type(e).__name__, e), file=sys.stderr)
    return res''',
   '''    跳过 = []
    res = _search_impl(q, k=k, floor=floor, vec_k=vec_k, lex_strong=lex_strong, rerank=rerank,
                       跳过=跳过)
    if 响铃 is not None:
        try:
            响铃(q, res)
        except Exception as e:          # noqa: BLE001 —— 响铃坏了不许把检索带崩
            _记(跳过, "响铃", "%s: %s" % (type(e).__name__, e))
    if isinstance(res, dict):
        res["跳过"] = 跳过
    return res''')

# ---------------------------------------------------------------- 十一、_drop_superseded
换("_drop_superseded 加 跳过", 'def _drop_superseded(res):', 'def _drop_superseded(res, 跳过=None):')
换("_drop_superseded 推翻导挪顶部+打印", '''    try:
        from run.共用.册 import 推翻 as supersede
        rep = {}
        kept = supersede.filter_segs(segs, rep)
    except Exception as e:
        print("推翻登记表用不上（%s: %s），这轮按没推翻处理" % (type(e).__name__, e),
              file=sys.stderr)
        return res''',
   '''    try:
        rep = {}
        kept = 推翻.filter_segs(segs, rep)
    except Exception as e:
        _记(跳过, "推翻登记表", "推翻登记表用不上（%s: %s），这轮按没推翻处理"
            % (type(e).__name__, e))
        return res''')
换("_drop_superseded 红", '''            print("红：检索结果被推翻登记滤空了（%s），这一问等于没答案" % rep["alarm"],
                  file=sys.stderr)''',
   '''            _记(跳过, "推翻登记表",
                "红：检索结果被推翻登记滤空了（%s），这一问等于没答案" % rep["alarm"])''')

# ---------------------------------------------------------------- 执行
for 名, 旧, 新, 次 in 对:
    n = s.count(旧)
    if n != 次:
        raise SystemExit("替换「%s」命中 %d 次（应为 %d）" % (名, n, 次))
    s = s.replace(旧, 新)

# ---------------------------------------------------------------- 删 main()
i = s.index("\n\ndef main():\n")
s = s[:i].rstrip("\n") + "\n"

# ---------------------------------------------------------------- 自检
for bad in ("print(", "file=sys.stderr", "sys.path.insert", "sys.stdout.reconfigure",
            "import 鸣铃", "from run.",
            "def main(", '__import__'):
    if bad in s:
        raise SystemExit("还剩：%s" % bad)

with io.open(p, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(s)
print("替换 %d 处，行数 %d -> %d" % (len(对), 原长, s.count("\n")))
