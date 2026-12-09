# -*- coding: utf-8 -*-
"""补一刀：把挖走 piece 之后剩下的那半边（语义选窗 + 重排那两段）也逐键比一遍。

为什么要有这一份：主对账那 18 条题压到的是闲话 / 库外 / 时间轴 / 含糊 / 待补 五个出口，
「时间定位」「待确认」「时间空档」三条一段都没走到——那是 piece 里最长的一段（语义挑窗、
片内重排、闸门），不盖住就等于没验。

老代码从哪来：.dsh-switchman\\backups\\WB-手术前留底-20261112-1041\\②V3工地手术前\\route.py
（2026-11-12 手术前留底）。它跟搬走的那份逐行比过，piece 和 13 个 helper 一个字不差，
只多了老 import（`import vec` / `import rerank`）——那两个模块 11-13 已经搬进册，
所以载入前把那两行换成册里的名字，别的一字不动。换的只有 import，不改逻辑。
"""
import json
import os
import sys
import types

留底 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前\route.py"
HERE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(os.path.dirname(HERE), "v3")
if V3 not in sys.path:
    sys.path.insert(0, V3)
os.chdir(V3)

from run.共用.册 import 时间片  # noqa: E402

问题 = [
    # —— 主对账那 18 条里能圈到日期的
    "11月4号早上6点聊了什么",
    "11月12号晚上干了什么",
    "上周那个事怎么样了",
    "那天说的那个东西",
    "换壳的时候要注意什么",
    "规矩里关于日审怎么说的",
    "今天天气怎么样",
    "改过几次赛道",
    "那段时间聊了什么",
    "昨天下午聊了什么",
    "11月4号上午九点干了什么",
    "11月20号聊了什么",
    "最近聊了什么",
    "记得不记得悬浮球",
    "换壳是什么时候",
    "我们聊过那个东西吗",
    "制府那事后来怎么弄的",
    "11月4号早上6点",
    # —— 专门往「时间定位 / 待确认 / 时间空档」上压：日期 + 主题词
    "11月12号换壳的时候要注意什么",
    "11月12号那天我们改了什么",
    "11月12号下午干了什么",
    "11月12号早上换壳聊了什么",
    "11月4号换壳怎么弄的",
    "11月4号那天聊了什么",
    "11月4号晚上九点干了什么",
    "11月6号悬浮球出了什么问题",
    "11月6号那天改了什么",
    "11月6号晚上聊了什么",
    "11月2号那天聊了什么",
    "11月7号换壳怎么说的",
    "昨天换壳的时候要注意什么",
    "上周换壳怎么弄的",
    "11月12号那段时间聊了什么",
    "11月12号记不记得换壳",
    "11月3号上午十点聊了什么",
    "11月4号早上7点聊了什么",
]


def 载旧():
    with open(留底, encoding="utf-8") as f:
        src = f.read()
    n = 0
    for 老, 新 in (("    import vec as vecmod", "    from run.共用.册 import 语义 as vecmod"),
                   ("    import rerank as rk", "    from run.共用.册 import 打分 as rk")):
        if 老 in src:
            src = src.replace(老, 新)
            n += 1
    m = types.ModuleType("route_旧")
    m.__file__ = 留底
    sys.modules["route_旧"] = m
    exec(compile(src, 留底, "exec"), m.__dict__)
    print("旧件载入：换了 %d 行 import（vec→语义 / rerank→打分）" % n)
    return m


def 一趟(模, q, segs_ok):
    try:
        return {"ok": True, "值": 模.piece(q, segs_ok=segs_ok)}
    except Exception as e:                                   # noqa: BLE001
        return {"ok": False, "错": "%s: %s" % (type(e).__name__, e)}


def 走(前, 后, 路, 差):
    if type(前) is not type(后):
        差.append((路, 前, 后))
        return
    if isinstance(前, dict):
        for k in sorted(set(前) | set(后)):
            if k not in 前 or k not in 后:
                差.append((路 + "." + str(k), 前.get(k, "（缺）"), 后.get(k, "（缺）")))
            else:
                走(前[k], 后[k], 路 + "." + str(k), 差)
        return
    if isinstance(前, list):
        if len(前) != len(后):
            差.append((路 + "[长度]", len(前), len(后)))
        for i, (a, b) in enumerate(zip(前, 后)):
            走(a, b, 路 + "[%d]" % i, 差)
        return
    if isinstance(前, float) and isinstance(后, float):
        if abs(前 - 后) > 1e-9:
            差.append((路, 前, 后))
        return
    if 前 != 后:
        差.append((路, 前, 后))


def main():
    旧 = 载旧()
    差, 出口 = [], {}
    for q in 问题:
        for 支, 关 in (("piece", True), ("piece_segs_off", False)):
            a, b = 一趟(旧, q, 关), 一趟(时间片, q, 关)
            r = (a["值"] if a["ok"] else None)
            名 = (r or {}).get("route") if isinstance(r, dict) else "None"
            出口[名] = 出口.get(名, 0) + 1
            走(a, b, "%s | %s" % (q, 支), 差)
    print("比了 %d 条 × 2 种调法；旧件出口分布：%s"
          % (len(问题), " / ".join("%s=%d" % (k, v) for k, v in sorted(出口.items(), key=lambda x: str(x[0])))))
    print("不一样的键 %d 处" % len(差))
    for 路, a, b in 差[:30]:
        print("  · %s：旧=%r 新=%r" % (路, a, b))
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", encoding="utf-8") as f:
            json.dump({"差异": [(p, repr(x), repr(y)) for p, x, y in 差]}, f,
                      ensure_ascii=False, indent=1)
    return 1 if 差 else 0


if __name__ == "__main__":
    sys.exit(main())
