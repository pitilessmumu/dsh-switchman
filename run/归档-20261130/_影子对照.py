# -*- coding: utf-8 -*-
"""影子块对照实验（只读，不改任何生产文件）。

怎么量的：
  46 条题（shadow.json 里自带的 q），答案就是它自己的 parent，同一个问题跑两遍检索：

  关：DSH_NO_SHADOW=1（生产代码里现成的开关）
  开：不设开关

  ⚠️ 实测发现：册\\候选池.py 第 49 行用 os.environ，但那份文件只 import 了 sys，
     没 import os。于是「开」这一侧会抛 NameError，被同一段的 try/except 吞掉，
     结果是**两种设置下影子块都不跑**——字面对照会得到一模一样的两份结果。
     所以本脚本在「开」这一侧把模块级的 os 在内存里补给它（候选池.os = os），
     只动本进程的名字空间，不动文件。这样量到的才是「影子块真开了会怎样」。
     字面口径（生产现状，两遍照原样跑）也一并量出来做对照。

  每次返回 k=10、NEIGH=0（关掉邻段扩展）：让返回列表就是重排顺序，排名才有意义。

输出：三组数（top-1 / top-3 / MRR）+ 影子独有进候选条数 + 噪声检查，全是实数。
"""
import builtins
import io
import json
import os
import sys
import time
import traceback
from pathlib import Path

这里 = Path(__file__).resolve()
场地 = 这里.parent.parent          # .dsh-switchman
工地 = 场地 / "v3"
工作区 = 场地.parent
sys.path.insert(0, str(工地))
os.environ["NEIGH"] = "0"          # 关邻段扩展：返回列表 = 重排顺序

from run.共用.册 import 找相关, 候选池, 影子, 语义  # noqa: E402

K = 10
影子.门槛 = 0.62


def 影子表():
    return json.load(io.open(工作区 / "memory-lab" / "index" / "shadow.json", encoding="utf-8"))


def 收_stderr(函数, *a, **kw):
    """跑一次，把 stderr 里的诊断收进返回里（影子块跳过那句话就在这儿）。"""
    旧 = sys.stderr
    sys.stderr = io.StringIO()
    try:
        r = 函数(*a, **kw)
        err = sys.stderr.getvalue()
    finally:
        sys.stderr = 旧
    return r, err


def 候选(q):
    out, events, lex, vtop = 候选池.candidates(q, 候选池.CAND)
    return [s.get("anchor") for s in out], vtop, len(lex)


def 重排(q):
    res = 找相关.search(q, k=K) or {}
    segs = res.get("segs") or []
    return ([s.get("anchor") for s in segs], res.get("route"), res.get("vtop"),
            [s.get("via") for s in segs if s.get("via")])


def 名次(锚s, parent):
    for i, a in enumerate(锚s, 1):
        if a == parent:
            return i
    return None


def 一轮(q, 开):
    """开=真 设「影子真跑」，开=假 走 DSH_NO_SHADOW。返回这一个个案的全部记录。"""
    if 开:
        os.environ.pop("DSH_NO_SHADOW", None)
    else:
        os.environ["DSH_NO_SHADOW"] = "1"
    错 = []
    t0 = time.time()
    try:
        候选锚, 候选vtop, nlex = 候选(q)
    except Exception as e:
        错.append("候选 %s: %s" % (type(e).__name__, e))
        候选锚, 候选vtop, nlex = [], None, 0
    try:
        回锚, route, vtop, vias = 重排(q)
    except Exception as e:
        错.append("重排 %s: %s" % (type(e).__name__, e))
        回锚, route, vtop, vias = [], None, None, []
    return {"候选": 候选锚, "回": 回锚, "route": route, "vtop": vtop or 候选vtop,
            "nlex": nlex, "vias": vias, "错": 错, "秒": round(time.time() - t0, 2)}


def 字面一轮(q):
    """生产现状：文件一个字不改、os 真没有，看两遍会不会一模一样。"""
    try:
        sys.modules  # noqa
        旧 = sys.stderr
        sys.stderr = io.StringIO()
        out, _e, _l, _v = 候选池.candidates(q, 候选池.CAND)
        err = sys.stderr.getvalue()
        sys.stderr = 旧
        return ([s.get("anchor") for s in out if s.get("via") == "shadow"], err.strip())
    except Exception as e:
        return ([], "%s: %s" % (type(e).__name__, e))


def 跑():
    items = 影子表()["items"]
    行们 = []
    t0 = time.time()
    # —— 第一段：生产现状（os 缺着）两遍，验证「开关根本没生效」——
    原样 = []
    for it in items[:3]:
        os.environ.pop("DSH_NO_SHADOW", None)
        甲 = 字面一轮(it["q"])
        os.environ["DSH_NO_SHADOW"] = "1"
        乙 = 字面一轮(it["q"])
        os.environ.pop("DSH_NO_SHADOW", None)
        原样.append((甲, 乙))
    print("【生产现状】前 3 条：影子命中=%s / 带开关=%s；stderr=%r"
          % ([a[0] for a, b in 原样], [b[0] for a, b in 原样], [a[1] for a, b in 原样]), flush=True)

    # —— 第二段：真跑两遍 ——
    没有os = 候选池.__dict__.get("os")
    候选池.os = os                     # 只补本进程的名字空间（模拟「import os 那行写上了」）
    try:
        for i, it in enumerate(items):
            q, parent = it["q"], it["parent"]
            带 = 一轮(q, True)
            不带 = 一轮(q, False)
            # 影子块自己命中了什么（门槛 0.62，最多 3 条）——不管有没有挤进候选都记下来
            try:
                影子命中 = [sp["parent"] for sp in 影子.search(q, k=3, floor=0.62)]
            except Exception:
                影子命中 = []
            try:
                n语义 = len(语义.search(q, k=候选池.CAND, floor=0.0).get("segs") or [])
            except Exception:
                n语义 = -1
            行 = {"i": i, "q": q, "parent": parent, "from": it.get("from"), "sim": it.get("sim"),
                  "影子命中": 影子命中, "n语义": n语义,
                  "带": 带, "不带": 不带,
                  "名次带": 名次(带["回"], parent), "名次不带": 名次(不带["回"], parent),
                  "候选名次带": 名次(带["候选"], parent),
                  "候选名次不带": 名次(不带["候选"], parent)}
            行们.append(行)
            print("[%02d/%d] %s 名次 带=%s 不带=%s | 候选 %s/%s 条 via=%s 影中=%s %ss" % (
                i + 1, len(items), parent, 行["名次带"], 行["名次不带"],
                len(带["候选"]), len(不带["候选"]), 带["vias"], 影子命中, 带["秒"]), flush=True)
    finally:
        if 没有os is None:
            候选池.__dict__.pop("os", None)
        else:
            候选池.os = 没有os
    汇总(行们, time.time() - t0)


def 汇总(行们, 总秒):
    n = len(行们)

    def 组(键):
        r = [x[键] for x in 行们]
        中 = [y for y in r if y]
        top1 = sum(1 for y in r if y == 1)
        top3 = sum(1 for y in r if y and y <= 3)
        mrr = sum((1.0 / y) for y in 中) / n
        return top1, top3, mrr, len(中)

    带 = 组("名次带")
    不带 = 组("名次不带")
    唯影 = sum(1 for x in 行们
               if x["候选名次带"] and not x["候选名次不带"])
    影中 = sum(1 for x in 行们 if x["影子命中"])
    影进 = sum(1 for x in 行们
               if set(x["带"]["候选"]) - set(x["不带"]["候选"]))
    # 噪声：带影子之后 parent 名次变差（含从有到无）
    def 排序键(v):
        return v if v else 99
    变差 = [x for x in 行们 if 排序键(x["名次带"]) > 排序键(x["名次不带"])]
    变好 = [x for x in 行们 if 排序键(x["名次带"]) < 排序键(x["名次不带"])]
    多段 = set()
    多条 = 0
    for x in 行们:
        新 = set(x["带"]["回"]) - set(x["不带"]["回"])
        多条 += len(新)
        多段 |= 新
    print("\n===== 汇总（%d 条题，k=%d，NEIGH=0）=====" % (n, K))
    print("影子块自己命中（sim≥0.62）的题：%d/%d；影子 parent 真进了候选池的题：%d/%d"
          % (影中, n, 影进, n))
    print("各题影子命中总数：%d" % sum(len(x["影子命中"]) for x in 行们))
    print("\n%-16s %8s %8s %8s %8s" % ("", "top-1", "top-3", "MRR", "出现过"))
    print("%-16s %7d/%-3d %7d/%-3d %8.4f %6d/%-3d" % ("带影子", 带[0], n, 带[1], n, 带[2], 带[3], n))
    print("%-16s %7d/%-3d %7d/%-3d %8.4f %6d/%-3d" % ("不带影子", 不带[0], n, 不带[1], n, 不带[2], 不带[3], n))
    print("%-16s %7d     %7d     %+8.4f %6d" % ("差值(带-不带)", 带[0] - 不带[0], 带[1] - 不带[1],
                                              带[2] - 不带[2], 带[3] - 不带[3]))
    print("\n只有靠影子才进候选的题：%d/%d" % (唯影, n))
    print("噪声：带影子后 parent 名次变差 %d 条、变好 %d 条、不变 %d 条"
          % (len(变差), len(变好), n - len(变差) - len(变好)))
    print("返回列表里多出来的段：共 %d 条（去重 %d 个不同锚点）" % (多条, len(多段)))
    print("多出来的锚点：%s" % sorted(多段))
    if 变差:
        print("变差的题：" + "；".join("%s %s→%s" % (x["parent"], x["名次不带"], x["名次带"]) for x in 变差))
    if 变好:
        print("变好的题：" + "；".join("%s %s→%s" % (x["parent"], x["名次不带"], x["名次带"]) for x in 变好))
    错们 = [(x["parent"], x["带"]["错"] + x["不带"]["错"]) for x in 行们 if x["带"]["错"] or x["不带"]["错"]]
    print("出错的题：%d %s" % (len(错们), 错们[:5]))
    print("总耗时 %.1f 秒" % 总秒)


def 假想():
    """假如影子 parent 真能进候选（修掉 os 那行之后的下一道坎也绕开），它值不值？

    只在内存里做：取 35 条候选 → 把影子命中的 parent 补进去 → 用生产那把重排尺
    （打分.rerank × 找相关.src_weight）重排 → 看 parent 排第几、能不能进前 10。
    生产文件一个字不动。
    """
    from run.共用.册 import 打分, 切词
    os.environ["DSH_NO_SHADOW"] = "1"
    items = 影子表()["items"]
    全 = 切词.parse_segments()
    本有 = 本有前十 = 影加 = 0
    影加前十 = 过门槛 = 0
    详 = []
    t0 = time.time()
    for it in items:
        q, parent = it["q"], it["parent"]
        cand, _e, lex, vtop = 候选池.candidates(q, 候选池.CAND)
        已有 = [s["anchor"] for s in cand]
        影 = 影子.search(q, 3, 0.62)
        新 = []
        for sp in 影:
            if sp["parent"] not in 已有 and sp["parent"] not in 新:
                新.append(sp["parent"])
        在 = parent in 已有
        本有 += 1 if 在 else 0
        锚们 = 已有 + [p for p in 新 if p != parent]
        文们 = [((全.get(a) or {}).get("text") or "") for a in 锚们]
        分 = 打分.rerank(q, 文们)
        加权 = [sc * 找相关.src_weight(a) for sc, a in zip(分, 锚们)]
        序 = sorted(range(len(锚们)), key=lambda i: -加权[i])
        保 = [i for i in 序 if 分[i] >= 找相关.RERANK_FLOOR]
        名 = (序.index(锚们.index(parent)) + 1) if parent in 锚们 else None
        名保 = (保.index(锚们.index(parent)) + 1) if parent in 保 else None
        if 在:
            本有前十 += 1 if (名保 and 名保 <= 10) else 0
        elif parent in 锚们:            # 影子把 parent 新加进来
            影加 += 1
            影加前十 += 1 if (名保 and 名保 <= 10) else 0
            过门槛 += 1 if 名保 else 0
            详.append((parent, round(分[锚们.index(parent)], 3), 名保))
        print("[%02d] %s 在候选=%s 影子新加=%s 重排名次=%s 过门槛名次=%s 分=%s" % (
            it["i"] + 1, parent, 在, 新, 名, 名保,
            round(分[锚们.index(parent)], 3) if parent in 锚们 else None), flush=True)
    n = len(items)
    print("\n===== 假想（影子真进候选会怎样）=====")
    print("46 条里 parent 本来就在 35 条候选中的：%d 条（其中加权后进前 10：%d）" % (本有, 本有前十))
    print("影子能把 parent 新加进候选的：%d 条（其中过 0.30 门槛：%d，进前 10：%d）"
          % (影加, 过门槛, 影加前十))
    print("假想 top-10 命中 = %d + %d = %d/46（基线 %d/46）" % (本有前十, 影加前十,
                                                        本有前十 + 影加前十, 本有前十))
    print("新加的那几条第几：%s" % 详)
    print("耗时 %.1f 秒" % (time.time() - t0))


if __name__ == "__main__":
    try:
        if "--假想" in sys.argv:
            假想()
        else:
            跑()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
