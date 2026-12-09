# coding: utf-8
"""查分拣·改后：撤了「定向关抽屉门」之后，同一批真题再跑一遍，跟改前那张表对着看。

改前（_分拣对账.txt，11:03）：对 5 / 门没开 5 / 抽屉真没有 5 / 认格超时 2。
这一版要看的只有三件事：
  一、还有没有「门没开」——现在 要判格 恒等于 use_llm，理论上应该 0；
  二、正题最终落点离原话多远（3 同段 / 2 同页 / 0 没落上）；
  三、反向题还闭不闭嘴——撤闸的代价是让模型每一句都看一眼 51 个格，
      反向题（红烧肉、李白、天气）最容易在这里被硬凑一格，必须单独核。

跑法：python .dsh-switchman\run\_查分拣-改后.py
输出：.dsh-switchman\run\_分拣对账-改后.txt
"""
import os
import sys
import time

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 共用.册 import 定位, 咀嚼, 找相关  # noqa: E402
from 模块 import 量具  # noqa: E402

出 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_分拣对账-改后.txt")


def 限时(fn, 秒):
    import concurrent.futures as cf
    ex = cf.ThreadPoolExecutor(max_workers=1)
    try:
        return ex.submit(fn).result(timeout=秒)
    except cf.TimeoutError:
        return {"超时": True}
    except Exception as e:  # noqa: BLE001
        return {"崩": "%s: %s" % (type(e).__name__, e)}
    finally:
        ex.shutdown(wait=False)


def 一道(q, 锚, 锚表):
    行 = {"q": q, "锚": 锚}
    x = 限时(lambda: 咀嚼.嚼(q), 20)
    嚼过 = x if isinstance(x, dict) and "词" in x else None
    y = 限时(lambda: 咀嚼.分析(嚼过), 10) if 嚼过 else None
    定向 = y if isinstance(y, dict) and "归谁" in y else None
    行["归谁"] = "／".join((定向 or {}).get("归谁") or []) or "（定不出）"

    t0 = time.time()
    r1 = 限时(lambda: 定位.route(q, use_llm=True, 嚼过=嚼过, 定向=定向), 90)
    行["分拣秒"] = round(time.time() - t0)
    if "超时" in r1 or "崩" in r1:
        行["外呼"] = "（整门超时/崩）"
        行["track"] = "-"
        行["分拣格"] = -1
    else:
        行["外呼"] = r1.get("外呼") or "（无此字段·老代码）"
        行["track"] = r1.get("track") or "-"
        行["分拣格"] = len(list(r1.get("cells") or []))

    t0 = time.time()
    r2 = 限时(lambda: 找相关.search(q, k=8), 240)
    行["生产秒"] = round(time.time() - t0)
    if "超时" in r2 or "崩" in r2:
        行["生产"] = "（超时/崩）"
        行["落点"] = "-"
        行["档"] = 0
    else:
        行["生产"] = r2.get("route") or "-"
        段 = r2.get("segs") or []
        行["落点"] = (段[0].get("anchor") if 段 else "-") or "-"
        行["段数"] = len(段)
        行["档"] = 量具._档(行["落点"], 锚, 锚表, 3) if 行["落点"] != "-" else 0
    return 行


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    锚表 = 量具._锚表()
    正 = [(c["q"], c.get("锚"), c.get("note") or "") for c in 量具.CASES if c.get("锚")]
    已 = set(q for q, _, _ in 正)
    for q, 锚 in [
        ("任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗", "2f86d109-031"),
        ("我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
        ("我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046"),
    ]:
        if q not in 已:
            正.append((q, 锚, ""))
    反 = [c["q"] for c in 量具.CASES if c.get("quiet")]

    print("改后对账：正题 %d 道、反向 %d 道" % (len(正), len(反)))
    表, 反表 = [], []
    for i, (q, 锚, _) in enumerate(正, 1):
        try:
            行 = 一道(q, 锚, 锚表)
        except Exception as e:  # noqa: BLE001
            行 = {"q": q, "锚": 锚, "档": 0, "生产": "炸了 %s" % type(e).__name__}
        行["序"] = i
        表.append(行)
        print("  %02d 档%d %-10s %s" % (i, 行.get("档", 0), 行.get("track", "-"), q[:32]))
        sys.stdout.flush()

    for i, q in enumerate(反, 1):
        try:
            r = 限时(lambda: 找相关.search(q, k=8), 240)
            if "超时" in r or "崩" in r:
                行 = {"q": q, "route": "（超时/崩）", "段数": -1}
            else:
                行 = {"q": q, "route": r.get("route") or "-", "段数": len(r.get("segs") or [])}
        except Exception as e:  # noqa: BLE001
            行 = {"q": q, "route": "炸了 %s" % type(e).__name__, "段数": -1}
        行["序"] = i
        反表.append(行)
        print("  反%02d %-14s 段%d  %s" % (i, 行.get("route"), 行.get("段数", -1), q[:30]))
        sys.stdout.flush()

    with open(出, "w", encoding="utf-8") as f:
        列 = ["序", "档", "q", "锚", "归谁", "外呼", "track", "分拣格", "分拣秒",
              "生产", "落点", "段数", "生产秒"]
        f.write("\t".join(列) + "\n")
        for 行 in 表:
            f.write("\t".join(str(行.get(k, "")) for k in 列) + "\n")
        f.write("\n== 反向 ==\n")
        f.write("序\troute\t段数\tq\n")
        for 行 in 反表:
            f.write("%s\t%s\t%s\t%s\n" % (行["序"], 行.get("route"), 行.get("段数"), 行["q"]))

    门没开 = [r for r in 表 if r.get("外呼") == "没问"]
    没问到 = [r for r in 表 if r.get("外呼") == "没问到"]
    满 = [r for r in 表 if r.get("档", 0) == 3]
    半 = [r for r in 表 if r.get("档", 0) == 2]
    空 = [r for r in 表 if r.get("档", 0) == 0]
    反漏 = [r for r in 反表 if (r.get("段数") or 0) > 0]
    print("\n同段 %d / 同页 %d / 没落上 %d　｜　门没开 %d　认格没问到 %d"
          % (len(满), len(半), len(空), len(门没开), len(没问到)))
    print("反向 %d 道里开口 %d 道%s" % (len(反表), len(反漏),
                                  ("：" + "、".join(r["q"][:14] for r in 反漏)) if 反漏 else ""))
    print("表：%s" % 出)
    return 0


if __name__ == "__main__":
    sys.exit(main())
