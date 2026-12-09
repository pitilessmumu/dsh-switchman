# -*- coding: utf-8 -*-
"""只补跑加注版漏掉的那 5 道（07/11/14/16/17），改回同一本账，不覆盖别的行。

加注版 17 道里有 5 道外呼没回来、被记 0 档，所以那版总分 10 是残疾数——
补完这 5 道才知道「加注」这条路到底行不行。原账先备份。
"""
import json, os, sys, time
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 找相关, 外呼
from 模块 import 量具

根 = os.path.join(os.getcwd(), ".dsh-switchman")
账路径 = os.path.join(根, "state", "转述一版-2026-11-18.json")
表 = json.load(open(账路径, encoding="utf-8"))
json.dump(表, open(账路径 + ".bak", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
锚表 = 量具._锚表()

补 = [7, 11, 14, 16, 17]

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

for r in 表:
    if r["序"] not in 补:
        continue
    q, 锚 = r["原话"], r["锚"]
    t0 = time.time()
    转 = None
    for 次 in range(3):
        try:
            转 = 外呼.chat(转述提示 % q, timeout=60)
        except Exception as e:
            转 = None
            r["转述错"] = "%s: %s" % (type(e).__name__, e)
        if 转 and 转.strip():
            break
        print("%02d 第 %d 次没回来" % (r["序"], 次 + 1))
        sys.stdout.flush()
        time.sleep(3)
    if not 转:
        r.update(转述="（没回来）", route="-", 落点="-", 档=0, 秒=round(time.time() - t0))
        print("%02d 三次都没回来" % r["序"])
        continue
    转 = 转.strip().strip("「」\"'").replace("\n", " ")[:200]
    r["转述"] = 转
    try:
        b = 找相关.search(转, k=8)
    except Exception as e:
        r.update(route="（崩）%s" % type(e).__name__, 落点="-", 档=0, 秒=round(time.time() - t0))
        print("%02d 崩了 %s" % (r["序"], e))
        continue
    segs = b.get("segs") or []
    落点 = (segs[0].get("anchor") if segs else "-")
    层 = 1 if b.get("route") == "格定位" else 3
    r["route"] = b.get("route")
    r["落点"] = 落点
    r["秒"] = round(time.time() - t0)
    r["档"] = 量具._档(落点, 锚, 锚表, 层) if 落点 != "-" else 0
    print("%02d 旧档%s→新档%s route=%-6s %s" % (r["序"], r["旧档"], r["档"], r["route"], 转[:44]))
    sys.stdout.flush()

json.dump(表, open(账路径, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def 数(xs):
    return sum(1 for x in xs if (x.get("档") or 0) >= 2)


print()
print("原话直接喂：%d/%d 到档2以上（总分 %d）" % (数([{"档": r.get("旧档")} for r in 表]), len(表),
                                       sum(r.get("旧档") or 0 for r in 表)))
print("转述加注后：%d/%d 到档2以上（总分 %d）" % (数(表), len(表), sum(r.get("档") or 0 for r in 表)))
print("账：", 账路径)
