# -*- coding: utf-8 -*-
"""按 WB 2026-11-18 13:30 回执改的这一版：转述不是「改写」，是「加注」。

原话 → 加注式转述 → 进插件 → 跟锚点比。考卷、锚点、判档口径一个字不动；
只把提示词从「改写成一句用来查记忆库的话」换成「原话原样留、只删纯元话语、只追加线索」。
每条题 180 秒硬上限：超时、外呼没回来、检索崩了都记一行继续，不把整批挂死。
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

产物 = os.path.join(根, "work", "转述加注-0517")
账路径 = os.path.join(产物, "加注版-账.json")
单题上限 = int(os.environ.get("转述单题秒") or 180)   # 单题硬上限，默认 180 秒
外呼秒 = int(os.environ.get("转述外呼秒") or 60)      # 一次外呼的 timeout；补跑长题时调大
外呼试 = int(os.environ.get("转述外呼试") or 2)       # 一道题外呼最多试几次

# 加注版提示词：四条全部来自 WB 11-18 13:30 回执，一条不多加。
转述提示 = (
    "你叫二夏。下面这句话是木木问你的原话。你的活不是改写，是「加注」："
    "把它变成一句用来查记忆库的话。\n"
    "四条，一条都不许违反：\n"
    "一，他原话里的错字、口语专名、只有他会用的叫法，一律原样保留。不许纠正，"
    "不许换成你认得的说法，不许在后面加解释。\n"
    "二，只允许删掉纯元话语（「你还记得吗」「我们聊过」「那个」这类没有实体、查不到东西的话）。\n"
    "三，只允许追加：时间线索、事由、实体。做法是把他原话（去掉第二条那些话）原样放在前面，"
    "把线索并列追加在后面，用空格隔开。是追加，不是替换——原话里的词一个都不许动。\n"
    "四，输出仍是一句话。\n"
    "只输出这一句，不要解释，不要引号，不要加序号。\n\n"
    "他的话：%s"
)

# --重跑 7,11,14：只重跑这几道，把结果合回旧账，不动别的行。
重跑 = []
for i, a in enumerate(sys.argv[1:]):
    if a == "--重跑" and i + 2 < len(sys.argv):
        重跑 = [int(x) for x in sys.argv[i + 2].replace("，", ",").split(",") if x.strip()]
if 重跑:
    表 = json.load(open(账路径, encoding="utf-8"))
    旧表 = {r["序"]: r for r in 表}
else:
    表, 旧表 = [], {}


def 跑一题(序):
    r = 旧[序]
    q, 锚 = r["q"], r["锚"]
    行 = {"序": 序, "原话": q, "锚": 锚, "旧档": r.get("档"), "旧route": r.get("生产")}
    t0 = time.time()
    转 = None
    for 次 in range(外呼试):
        try:
            转 = 外呼.chat(转述提示 % q, timeout=外呼秒)
        except Exception as e:
            转 = None
            行["转述错"] = "%s: %s" % (type(e).__name__, e)
        if 转 and 转.strip():
            break
    if not 转:
        行.update(转述="（没回来）", route="-", 落点="-", 档=0, 秒=round(time.time() - t0),
                  状态="转述没回来")
        return 行
    转 = 转.strip().strip("「」\"'").replace("\n", " ")[:200]
    行["转述"] = 转
    try:
        b = 找相关.search(转, k=8)
    except Exception as e:
        行.update(route="（崩）%s" % type(e).__name__, 落点="-", 档=0,
                  秒=round(time.time() - t0), 状态="检索崩")
        return 行
    segs = b.get("segs") or []
    落点 = (segs[0].get("anchor") if segs else "-")
    层 = 1 if b.get("route") == "格定位" else 3
    行["route"] = b.get("route")
    行["落点"] = 落点
    行["秒"] = round(time.time() - t0)
    行["档"] = 量具._档(落点, 锚, 锚表, 层) if 落点 != "-" else 0
    行["状态"] = "正常" if 落点 != "-" else "没落上"
    return 行


def 带超时(序, 秒=单题上限):
    """一题一个硬上限。超时就不等它，记一行「超时」，下一题照跑。

    线程杀不掉，所以收尾用 os._exit 退出，别让一条挂住的线程把整批拖在出口。
    """
    import concurrent.futures as _cf
    ex = _cf.ThreadPoolExecutor(max_workers=1)
    try:
        return ex.submit(跑一题, 序).result(timeout=秒)
    except _cf.TimeoutError:
        return {"序": 序, "原话": 旧[序]["q"], "锚": 旧[序]["锚"], "旧档": 旧[序].get("档"),
                "旧route": 旧[序].get("生产"), "转述": "（超时）", "route": "-",
                "落点": "-", "档": 0, "秒": 秒, "状态": "超时"}
    finally:
        ex.shutdown(wait=False)


for 序 in (重跑 or sorted(旧)):
    t0 = time.time()
    行 = 带超时(序)
    行.setdefault("秒", round(time.time() - t0))
    if 重跑:
        旧表[序] = 行
    else:
        表.append(行)
    print("%02d 旧档%s→新档%s route=%-6s %s %s" % (
        行["序"], 行.get("旧档"), 行.get("档"), str(行.get("route"))[:6],
        str(行.get("转述"))[:40], 行.get("状态")), flush=True)

if 重跑:
    表 = json.load(open(账路径, encoding="utf-8"))
    表 = [旧表[r["序"]] if r["序"] in 旧表 else r for r in 表]
    表.sort(key=lambda r: r["序"])


def 数(xs):
    return sum(1 for x in xs if (x.get("档") or 0) >= 2)


print()
print("原话直接喂：%d/%d 到档2以上（总分 %d）" % (数([{"档": r.get("旧档")} for r in 表]), len(表),
                                       sum(r.get("旧档") or 0 for r in 表)))
print("加注后再喂：%d/%d 到档2以上（总分 %d）" % (数(表), len(表), sum(r.get("档") or 0 for r in 表)))
print("超时/报错：", [(r["序"], r.get("状态")) for r in 表 if r.get("状态") not in ("正常", "没落上")])
json.dump(表, open(账路径, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("账：", 账路径)
sys.stdout.flush()
os._exit(0)
