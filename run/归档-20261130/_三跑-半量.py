# coding: utf-8
"""三跑对照的一跑：同一套 17 道真题、同一台机、同一把尺子（尺.一道）。

用法（每跑一个独立进程，避免 找相关._route_cache 把上一跑的结果带进来）：
    DSH_候选筛=0        python _三跑-半量.py 不筛
    DSH_候选筛=仅剔死   python _三跑-半量.py 仅剔死
    DSH_候选筛=1        python _三跑-半量.py 全量筛

不洗名单（不替换 定位._cells）——生产路吃的是 60 条原样候选，死条目就在里面；
「仅剔死」这一跑才把 60 洗成柜里 50 格。上一轮 8/2/6/12 的基线是尺子自己先洗了
50 格再量的（_对账-筛关.json 名单：候选 60／念 50），所以「仅剔死」才跟它同条件。

落：_三跑-<标签>.out.txt（列与 _对账-*.out.txt 一致，另加 候选数／真值在候选）。
"""
import ast
import json
import os
import sys
import time

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 模块 import 量具  # noqa: E402
from 共用.册 import 定位, 咀嚼, 抽屉, 存储  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
临 = os.path.dirname(os.path.abspath(__file__))
# 冻结的旧尺（284 行、一道(5 参)、位置口径）。现场那份 分拣尺.py 在 2026-11-19 02:03:46
# 被并发改成语义口径了，拿它跑三跑就不再是同一把尺；这一份从 01:39 备件抄来锁死。
import importlib.util as _iu  # noqa: E402

_spec = _iu.spec_from_file_location("三跑尺", os.path.join(临, "_三跑-尺.py"))
尺 = _iu.module_from_spec(_spec)
_spec.loader.exec_module(尺)


def 候选名(q, 模):
    """这一跑实际塞给模型的格名集合（只用于记账，不影响 route）。"""
    if 模 == "关":
        return [尺.净(c["head"]) for c in 定位.cells()]
    if 模 == "仅剔死":
        return [c["head"] for c in 定位._候选条目(定位.cells())]
    return [c["head"] for c in 定位.筛候选(q, 嚼过=咀嚼.嚼(q))]


def 主(标签):
    sys.stdout.reconfigure(encoding="utf-8")
    模 = 定位.筛模式()
    print("=== %s｜DSH_候选筛=%r｜模=%s ===" % (标签, os.environ.get("DSH_候选筛"), 模))
    柜 = 抽屉.读()
    con = 存储.connect()
    锚表 = 量具._锚表()
    题 = [(c["q"], c.get("锚")) for c in 量具.CASES if c.get("锚")]
    已 = set(q for q, _ in 题)
    for q, 锚 in [("任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗", "2f86d109-031"),
                  ("我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
                  ("我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046")]:
        if q not in 已:
            题.append((q, 锚))
    限 = int(os.environ.get("三跑_只跑前", "0") or 0)
    if 限:
        题 = 题[:限]

    表 = []
    for i, (q, 锚) in enumerate(题, 1):
        t0 = time.time()
        try:
            行 = 尺.一道(q, 锚, 柜, con, 锚表)
        except Exception as e:  # noqa: BLE001
            行 = {"q": q, "锚": 锚, "该进抽屉": False, "真值格": set(), "判出名": [],
                  "外呼": "炸了 %s" % type(e).__name__, "track": "-", "生产": "-",
                  "落点": "-", "档": 0, "答对": False, "错位": False, "判对": False}
        候 = 候选名(q, 模)
        真 = set(行.get("真值格") or ())
        行["候选数"] = len(候)
        行["真值在候选"] = bool(真 & set(候))
        行["候选含归档结构"] = "归档结构" in 候
        行["序"] = i
        表.append(行)
        print("  %02d %-4s %-8s 候选%-3d 真值在=%-5s 判对%-2s 档%d %4.0f秒 %s"
              % (i, "该进" if 行["该进抽屉"] else "—", (行.get("外呼") or "-")[:8],
                 len(候), "是" if 行["真值在候选"] else "否",
                 "是" if 行.get("判对") else "否", 行["档"], time.time() - t0, q[:24]))
        sys.stdout.flush()
    con.close()

    应进 = [r for r in 表 if r["该进抽屉"]]
    门 = [r for r in 应进 if r.get("外呼") == "问了"]
    对 = [r for r in 门 if r.get("判对")]
    print("\n%s：门开 %d/%d｜判对 %d｜给不出柜里格 %d｜总分 %d"
          % (标签, len(门), len(应进), len(对), len(门) - len(对), sum(r["档"] for r in 表)))
    print("没回来题号：%s" % ("、".join(r["序"].__str__() for r in 应进 if r.get("外呼") != "问了") or "无"))

    列 = ["序", "该进抽屉", "外呼", "track", "真值格", "判出名", "判出格", "旧名无对应",
          "判对", "生产", "落点", "档", "答对", "错位", "q", "候选数", "真值在候选", "候选含归档结构"]
    p = os.path.join(临, "_三跑-%s.out.txt" % 标签)
    with open(p, "w", encoding="utf-8") as f:
        f.write("\t".join(列) + "\n")
        for r in 表:
            f.write("\t".join(str(r.get(k, "")) for k in 列) + "\n")
    jp = os.path.join(临, "_三跑-%s.json" % 标签)
    with open(jp, "w", encoding="utf-8") as f:
        json.dump({"标签": 标签, "模": 模,
                   "行": [{k: (sorted(v) if isinstance(v, set) else v) for k, v in r.items()}
                          for r in 表]}, f, ensure_ascii=False, indent=1)
    print("表：%s" % p)
    return 0


if __name__ == "__main__":
    sys.exit(主(sys.argv[1] if len(sys.argv) > 1 else "未命名"))
