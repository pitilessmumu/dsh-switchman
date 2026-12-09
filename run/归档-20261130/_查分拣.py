# coding: utf-8
"""查分拣：同一道真题跑三遍，看「抽屉到底能不能命中」跟「真链路把它分给了谁」差在哪。

木木 10:38 的原话：他在抽屉里边能找到答案，但是却将它丢给了时间轴或者全量，
丢给全量其实还好，但丢给时间轴就有很大的问题。

三遍怎么跑：
  ① 裸判：定位.route(q, use_llm=True, 定向=None) —— 强迫抽屉问模型认格。
     这是「抽屉里到底有没有答案」的上界：门开着，它得说点什么。
  ② 生产：找相关.search(q) —— 真链路，route 就是最后停的那一层。
  ③ 分拣：定位.route(q, 嚼过, 定向) —— 跟真链路同一份料，看它自己怎么判 track。

要分的错只有两类（这就是「分拣」要单记的账）：
  · 门没开：分析器判「归谁」不含认格（多半是找相关/认节），抽屉压根不问模型 → cells 空。
    这时候裸判却有格子命中，就是分拣把它丢了 —— 丢给时间轴比丢给全量坏。
  · 认出不来：门开了，模型说「哪一格都不是」。那是认格的错（格描述/模型的事），不是分拣的错。

track="都不是" 也拆两种：
  · 真不属于：分析器说这句不是格（归谁非空且不含认格）→ note 里写着
  · 认不出来：分析器说像认格、模型却说都不是 → note 里写着那条冲突

跑法：python .dsh-switchman\run\_查分拣.py
输出：.dsh-switchman\run\_分拣对账.txt（表） + 屏幕上几行结论
"""
import os
import sys
import time

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 共用.册 import 定位, 咀嚼, 找相关  # noqa: E402
from 模块 import 量具  # noqa: E402

出 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_分拣对账.txt")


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


def 一道(q, 锚):
    行 = {"q": q, "锚": 锚}

    # 嚼一次，三遍共用（真链路也是自己嚼，这里只是为了让三遍吃同一份料）
    x = 限时(lambda: 咀嚼.嚼(q), 20)
    嚼过 = x if isinstance(x, dict) and "词" in x else None
    y = 限时(lambda: 咀嚼.分析(嚼过), 10) if 嚼过 else None
    定向 = y if isinstance(y, dict) and "归谁" in y else None
    行["归谁"] = "／".join((定向 or {}).get("归谁") or []) or ("定不出：" + ((定向 or {}).get("缺") or "")[:40])
    行["要判格"] = bool(定向 is not None and 定向.get("归谁")
                       and "认格" not in 定向["归谁"] and "时间片" not in 定向["归谁"])
    # 要判格=False 有两种：归谁里没认格 → 门没开；或者干脆没定向（那门是开的）

    # ① 裸判：强迫问抽屉
    t0 = time.time()
    r1 = 限时(lambda: 定位.route(q, use_llm=True, 嚼过=嚼过, 定向=None), 150)
    行["裸判秒"] = round(time.time() - t0)
    if "超时" in r1 or "崩" in r1:
        行["裸判格"] = -1
        行["裸判话"] = "超时或崩了：%s" % (r1.get("超时") and "超时" or r1.get("崩"))
    else:
        cs1 = list(r1.get("cells") or [])
        行["裸判格"] = len(cs1)
        行["裸判话"] = "、".join(cs1[:3]) or "-"

    # ③ 分拣：跟真链路同一份料
    r3 = 限时(lambda: 定位.route(q, use_llm=True, 嚼过=嚼过, 定向=定向), 150)
    if "超时" in r3 or "崩" in r3:
        行["track"] = "（超时/崩）"
        行["note"] = str(r3)[:60]
    else:
        行["track"] = r3.get("track") or "-"
        行["分拣格"] = len(list(r3.get("cells") or []))
        行["note"] = (r3.get("note") or "")[:70]

    # ② 生产：真链路
    t0 = time.time()
    r2 = 限时(lambda: 找相关.search(q, k=8), 240)
    行["生产秒"] = round(time.time() - t0)
    if "超时" in r2 or "崩" in r2:
        行["生产"] = "（超时/崩）"
        行["落点"] = str(r2)[:60]
    else:
        行["生产"] = r2.get("route") or "-"
        段 = r2.get("segs") or []
        行["落点"] = (段[0].get("anchor") if 段 else "-") or "-"

    # 判词
    格 = 行.get("裸判格", -1)
    产 = 行["生产"]
    if 格 > 0 and 产 != "格定位":
        行["判定"] = "错·门没开→%s" % 产
    elif 格 == 0 and 产 == "格定位":
        行["判定"] = "怪·抽屉空手却接走"
    elif 格 > 0 and 产 == "格定位":
        行["判定"] = "对·抽屉接走"
    elif 格 == 0:
        行["判定"] = "空·抽屉也没有（%s）" % 产
    else:
        行["判定"] = "裸判没跑成"
    return 行


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

    题 = [(c["q"], c.get("锚") or "-") for c in 量具.CASES if c.get("锚")]
    # 木木自己那四道（10-17 真问句），只收还没进卷的
    已 = set(q for q, _ in 题)
    for 号, q, 锚 in [
        ("①", "任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗", "2f86d109-031"),
        ("③", "我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
        ("④", "我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046"),
    ]:
        if q not in 已:
            题.append((q, 锚))

    print("查分拣：%d 道真题（裸判 / 生产 / 分拣，同一份嚼果）" % len(题))
    表 = []
    for i, (q, 锚) in enumerate(题, 1):
        t0 = time.time()
        try:
            行 = 一道(q, 锚)
        except Exception as e:  # noqa: BLE001
            行 = {"q": q, "锚": 锚, "判定": "炸了：%s: %s" % (type(e).__name__, e)}
        行["序"] = i
        表.append(行)
        print("  %02d %-6s %s" % (i, 行.get("判定", "?"), q[:34]))
        sys.stdout.flush()

    列 = ["序", "判定", "q", "锚", "归谁", "要判格", "裸判格", "裸判话", "裸判秒",
          "track", "分拣格", "note", "生产", "落点", "生产秒"]
    with open(出, "w", encoding="utf-8") as f:
        f.write("\t".join(列) + "\n")
        for 行 in 表:
            f.write("\t".join(str(行.get(k, "")) for k in 列) + "\n")

    错 = [r for r in 表 if str(r.get("判定", "")).startswith("错")]
    怪 = [r for r in 表 if str(r.get("判定", "")).startswith("怪")]
    空 = [r for r in 表 if str(r.get("判定", "")).startswith("空")]
    对 = [r for r in 表 if str(r.get("判定", "")).startswith("对")]
    print("\n对 %d / 错·门没开 %d / 怪 %d / 空 %d / 其它 %d"
          % (len(对), len(错), len(怪), len(空), len(表) - len(对) - len(错) - len(怪) - len(空)))
    if 错:
        print("门没开丢给别层的：")
        for r in 错:
            print("  %02d %-12s 归谁=%-10s 裸判 %s 格 → %s   %s"
                  % (r["序"], r["判定"], r.get("归谁", ""), r.get("裸判格", "?"),
                     r.get("生产", ""), r["q"][:40]))
    print("\n表：%s" % 出)
    return 0


if __name__ == "__main__":
    sys.exit(main())
