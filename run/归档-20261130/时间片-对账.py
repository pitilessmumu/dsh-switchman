# -*- coding: utf-8 -*-
"""时间片搬家的对账底稿：同一批问题，逐个调 piece，把返回原样存成 json。

用法（工作目录设在 v3，或者不设也行——下面按文件位置自己找 v3）：
    python .dsh-switchman\\tools\\时间片-对账.py <输出.json>

搬前跑一次、搬后跑一次，再拿 时间片-比对.py 逐键对。
问题表故意带上四种出口：闲话 / 库外 / 时间轴 / 时间定位 / 含糊 / 待补，
还有只有名字没有日期、有名字又带「什么时候」这两种岔路。
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))          # ...\.dsh-switchman\tools
场地 = os.path.dirname(HERE)                              # ...\.dsh-switchman
V3 = os.path.join(场地, "v3")
if V3 not in sys.path:
    sys.path.insert(0, V3)

import route  # noqa: E402  —— 搬前它在 v3 根上，搬后它还从册里带回来

问题 = [
    # —— 题面要求的那 9 条
    "11月4号早上6点聊了什么",
    "11月12号晚上干了什么",
    "上周那个事怎么样了",
    "那天说的那个东西",
    "换壳的时候要注意什么",
    "规矩里关于日审怎么说的",
    "今天天气怎么样",
    "改过几次赛道",
    "那段时间聊了什么",
    # —— 多补几条，专门压别的出口
    "昨天下午聊了什么",            # 相对日期（今天-1）
    "11月4号上午九点干了什么",     # 具体钟点
    "11月20号聊了什么",            # 库外
    "最近聊了什么",                # 有时间意图、锁不到哪天
    "记得不记得悬浮球",            # 记忆问法 + 名字
    "换壳是什么时候",              # 名字 + 「什么时候」→ 给轴
    "我们聊过那个东西吗",          # 记忆问法、一个把手都没给
    "制府那事后来怎么弄的",        # 名字 + 非问时问法 → 交回上面几层
    "11月4号早上6点",              # 有时间、没动作词 → 闲话
]


def 一趟(q, segs_ok):
    try:
        return {"ok": True, "值": route.piece(q, segs_ok=segs_ok)}
    except Exception as e:                                  # noqa: BLE001
        return {"ok": False, "错": "%s: %s" % (type(e).__name__, e)}


def main():
    if len(sys.argv) < 2:
        print("用法：python 时间片-对账.py <输出.json>")
        return 2
    底 = {"问题": 问题, "条目": []}
    for q in 问题:
        底["条目"].append({
            "q": q,
            "piece": 一趟(q, True),
            "piece_segs_off": 一趟(q, False),
        })
    with open(sys.argv[1], "w", encoding="utf-8") as f:
        json.dump(底, f, ensure_ascii=False, indent=1, sort_keys=True, default=repr)
    print("存了 %d 条 × 2 种调法 -> %s" % (len(问题), sys.argv[1]))
    # 顺手把出口分布报一行，方便一眼看出这批题压到了哪几个出口
    出口 = {}
    for x in 底["条目"]:
        r = x["piece"]["值"] if x["piece"]["ok"] else None
        出口[(r or {}).get("route") if isinstance(r, dict) else "None"] = \
            出口.get((r or {}).get("route") if isinstance(r, dict) else "None", 0) + 1
    print("出口分布：%s" % " / ".join("%s=%d" % (k, v) for k, v in sorted(出口.items(), key=lambda x: str(x[0]))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
