# coding: utf-8
"""探：只看本地词面，不看模型——17 道真题的候选筛能筛出什么、真值格在不在筛出来的里面。

只读库、只跑本地规则。步骤：
  1. 把 ac000005 的 60 条分成「柜里还活着的」和「柜里已没有的旧条目」；
  2. 每条活格取一个干净名（柜名），死格直接不进候选池；
  3. 用 切词.terms 的实词去压格名 / 别名 / 柜里的「说法」，按重合度排前 3；
  4. 拿分拣尺那套真值（原话锚 → 针 → 格集）对：真值格有没有落在候选里。
"""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 共用.册 import 定位, 切词, 抽屉, 存储  # noqa: E402
from 模块 import 量具  # noqa: E402

# 旧条目名 → 柜格名（与 分拣尺.py 同一张表；这里只探，量的时候以分拣尺为准）
旧名 = {
    "换壳（自动开新会话这件事）": "换壳",
    "鼠标侧键听写": "侧键",
    "摘要引擎从 3B 换到 7B": "",
    "记忆检索（四层编号：A 切分 / B 召回 / C 排序 / D 判决）": "检索层",
    "记忆该怎么做（还没开工）": "",
    "球和桌面挂件融合（2026-11-01 09:35 立项，还没开工）": "球（挂件）",
    "说话和变声那套链（2026-10-30 定，2026-11-02 从流水账补成条目）": "说话方式",
    "后台服务起子进程别弹黑窗（2026-11-01 20:29 修好）": "",
    "任务先派鸡蛋（2026-11-01 10:15 定，当天放宽）": "",
    "电池坏了要报告并停手（2026-11-01 21:00 定）": "",
    "悬浮球（球）": "球（挂件）",
    "时间轴（顺时间爬的那条腿）": "时间轴",
    "音表（语音转文字的错字兜底）": "",
    "错题集（踩过的坑）": "错题集",
    "中文结构（中文何时算说完、词边界怎么划）": "中文结构",
}


def 净(名):
    import re
    return re.sub(r"[（(][^（）()]*架\s*\d+\.\d+[）)]\s*$", "", str(名 or "").strip()).strip()


def 柜名表():
    g = 抽屉.读()
    out = {}
    for x in g.get("格") or []:
        out[x["名"]] = x.get("说法") or ""
    return out


def 候选条目(cs, 柜):
    """cs → [{anchor, 名, 别名, 活}]，死格活=False（不进候选）。"""
    out = []
    for c in cs:
        h = c["head"]
        名 = 净(h)
        if 名 in 柜:
            out.append({"anchor": c["anchor"], "名": 名, "别名": c["alias"],
                        "说法": 柜[名], "活": True})
        elif h in 旧名:
            m = 旧名[h]
            out.append({"anchor": c["anchor"], "名": m or 名, "别名": c["alias"],
                        "说法": 柜.get(m, ""), "活": bool(m)})
        else:
            out.append({"anchor": c["anchor"], "名": 名, "别名": c["alias"],
                        "说法": "", "活": 名 in 柜})
    return out


def 打分(q, 条, 嚼过=None):
    词 = []
    if isinstance(嚼过, dict):
        词 = [w for w in (嚼过.get("词") or []) if len(w) >= 2 and not 切词.is_func_word(w)]
    if not 词:
        词 = [w for w in 切词.terms(q) if len(w) >= 2 and not 切词.is_func_word(w)]
    s = 0
    for w in 词:
        if w in 条["名"]:
            s += 3
        if w in (条["别名"] or ""):
            s += 2
        if w in (条["说法"] or ""):
            s += 2
    return s, 词


def main():
    cs = 定位.cells()
    柜 = 柜名表()
    条们 = 候选条目(cs, 柜)
    活 = [x for x in 条们 if x["活"]]
    死 = [x for x in 条们 if not x["活"]]
    print("cells %d｜活 %d｜死 %d" % (len(cs), len(活), len(死)))
    print("死格：", "／".join(x["名"] for x in 死))

    题 = [(c["q"], c.get("锚")) for c in 量具.CASES if c.get("锚")]
    已 = set(q for q, _ in 题)
    for q, 锚 in [("任务清单跟我 deepseek 上面那个蓝色能点开的任务清单是一个东西吗", "2f86d109-031"),
                  ("我记得我们聊过中文结构的 当时我记得我们还聊过不知一次的来者 你还记得吗", "aef2fa70-2642"),
                  ("我记得我们聊过要将悬浮球和桌面宠物融合 做一个我们自己的桌宠 我们写过这方面的代码和方案吗", "2f86d109-046")]:
        if q not in 已:
            题.append((q, 锚))

    # 真值：借分拣尺那份（原话锚 → 针 → 格集）
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import 分拣尺
    柜账 = 抽屉.读()
    con = 存储.connect()
    hit = 0
    print("\n序 真值格 候选(分) 词")
    for i, (q, 锚) in enumerate(题, 1):
        真, 话 = 分拣尺.真值(柜账, con, 锚)
        sc = sorted(((打分(q, x)[0], x) for x in 活), key=lambda t: -t[0])
        top = [x for s, x in sc if s > 0][:3]
        名们 = [x["名"] for x in top]
        中 = bool(set(名们) & 真)
        hit += 1 if 中 else 0
        print("%02d %-4s %-46s %s" % (
            i, "中" if 中 else "空", "／".join("%s(%d)" % (x["名"][:8], s) for s, x in sc[:3] if s > 0) or "（零重合）",
            "／".join(打分(q, 活[0])[1][:6])))
        print("     真值：%s" % ("／".join(sorted(真)) or "（无）"))
    con.close()
    print("\n真值格落进候选前 3：%d/%d" % (hit, len(题)))


if __name__ == "__main__":
    main()
