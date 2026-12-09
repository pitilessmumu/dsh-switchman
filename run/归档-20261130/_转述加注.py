# -*- coding: utf-8 -*-
"""按木木 2026-11-18 13:12 定下来的走法重跑：原话 → 模型转述 → 转述句进插件 → 跟锚点比。

考卷不动、锚点不动，只在入口加这一跳。之前所有的数是「原话直接递给插件」量的，
那条路真跑起来不会走——转述这一步一直是二夏在做，测试里从来没模拟过。
"""
import json, os, sys, time
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 找相关, 外呼
from 模块 import 量具

根 = os.path.join(os.getcwd(), ".dsh-switchman")
账 = json.load(open(os.path.join(根, "state", "分拣尺-2026-11-18.json"), encoding="utf-8"))
旧 = {r["序"]: r for r in 账["行"]}
锚表 = 量具._锚表()

转述提示 = (
    "你叫二夏。下面这句话是木木问你的原话。请把它整理成一句用来查记忆库的话，但必须守三条：\n"
    "一，他原话里的错字、口语叫法、只有他会用的词，一个字都不许改（他说「质谱」就保留「质谱」，"
    "他说「那个圆的」就保留「圆」）。\n"
    "二，只删掉没有东西可查的客套和空话（「你还记得吗」「我们聊过」「你知道」「对吧」）。\n"
    "三，删完之后，在后面并列追加相关的线索（时间、事由、具体的东西），用空格隔开；"
    "这些是追加，不是替换，前面他说的词一个都不要动。\n"
    "只输出整理后的那一行，不要解释，不要引号，不要加序号。\n\n"
    "他的话：%s"
)

表 = []
for 序 in sorted(旧):
    r = 旧[序]
    q, 锚 = r["q"], r["锚"]
    行 = {"序": 序, "原话": q, "锚": 锚, "旧档": r.get("档"), "旧route": r.get("生产")}
    t0 = time.time()
    try:
        转 = 外呼.chat(转述提示 % q, timeout=45)
    except Exception as e:
        转 = None
        行["转述错"] = "%s: %s" % (type(e).__name__, e)
    if not 转:
        行.update(转述="（没回来）", route="-", 落点="-", 档=0, 秒=round(time.time() - t0))
        表.append(行)
        print("%02d 转述没回来" % 序)
        continue
    转 = 转.strip().strip("「」\"'").replace("\n", " ")[:200]
    行["转述"] = 转
    try:
        b = 找相关.search(转, k=8)
    except Exception as e:
        行.update(route="（崩）%s" % type(e).__name__, 落点="-", 档=0, 秒=round(time.time() - t0))
        表.append(行)
        print("%02d 崩了 %s" % (序, e))
        continue
    segs = b.get("segs") or []
    落点 = (segs[0].get("anchor") if segs else "-")
    层 = 1 if b.get("route") == "格定位" else 3
    行["route"] = b.get("route")
    行["落点"] = 落点
    行["秒"] = round(time.time() - t0)
    行["档"] = 量具._档(落点, 锚, 锚表, 层) if 落点 != "-" else 0
    表.append(行)
    print("%02d 旧档%s→新档%s route=%-6s %s" % (序, 行["旧档"], 行["档"], 行["route"], 转[:44]))
    sys.stdout.flush()

def 数(xs):
    return sum(1 for x in xs if (x.get("档") or 0) >= 2)

print()
print("原话直接喂：%d/%d 到档2以上（总分 %d）" % (数([{"档": r.get("旧档")} for r in 表]), len(表),
                                       sum(r.get("旧档") or 0 for r in 表)))
print("转述后再喂：%d/%d 到档2以上（总分 %d）" % (数(表), len(表), sum(r.get("档") or 0 for r in 表)))
p = os.path.join(根, "state", "转述一版-2026-11-18.json")
json.dump(表, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("账：", p)
