# -*- coding: utf-8 -*-
"""补标签：柜里有针、抽屉树里却没有那枚快捷方式的，只把那几枚建出来。

只用 生成.拼清单()（口径全在册里），自己只挑「目标路径还不存在」的那些——
已经有的一个字节都不碰，也不删任何东西（那是 生成.刷 的活，这里不干）。

用法：python .dsh-switchman\\run\\_补标签.py [--干跑]
"""
import argparse
import json
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(_HERE), "v3", "run"))
sys.path.insert(0, _HERE)

import 针数守卫 as 守卫  # noqa: E402
from 共用.册 import 抽屉, 生成, 路径 as 路径册  # noqa: E402


def 缺们(柜):
    """[(天, 段, x, y)]：树里没有对应 .lnk 的针眼。判法和守卫同一套（取树）。"""
    树, _怪 = 守卫.树指数()
    出 = []
    for g in 柜.get("格") or []:
        x, y = g.get("x"), g.get("y")
        钟 = []
        for k in 柜.get("针") or []:
            if [x, y] not in (k.get("格") or []):
                continue
            天, 段 = str(k.get("天") or ""), str(k.get("段") or "")
            起 = 段.split("-")[0].strip()
            止 = 段.split("-")[1].strip() if "-" in 段 else 起
            if 守卫.取树(树, 天, "%d.%d" % (x, y), (起.replace(":", ""), 止.replace(":", ""))) is None:
                出.append((天, 段, x, y))
    return 出


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--干跑", action="store_true")
    a = p.parse_args()
    柜 = 抽屉.读()
    缺 = 缺们(柜)
    if not 缺:
        print("补标签：不缺，抽屉里每一枚针眼的快捷方式都在。")
        return 0
    按天 = {}
    for 天, 段, x, y in 缺:
        按天.setdefault(天, set()).add((x, y))
    print("补标签：缺 %d 枚，分在 %d 天：%s"
          % (len(缺), len(按天), "、".join("%s(%d)" % (t, len(v)) for t, v in sorted(按天.items()))))

    建手 = 路径册.快捷方式建手()
    if not 建手.is_file():
        print("补标签：缺建快捷方式的助手 %s，先别建。" % 建手)
        return 1

    成数 = 0
    for 天 in sorted(按天):
        条目, _前五, _锚, _针数 = 生成.拼清单(柜, 天)
        要 = [e for e in 条目 if (int(e["坐标"].split(".")[0]), int(e["坐标"].split(".")[1])) in 按天[天]
              and not os.path.exists(e["path"])]
        if not 要:
            print("  %s：算出来的清单里没有要补的那几枚（名字口径对不上），先跳过" % 天)
            continue
        print("  %s：建 %d 枚（这一天清单共 %d 枚，已有的跳过）" % (天, len(要), len(条目)))
        if a.干跑:
            for e in 要[:3]:
                print("     · " + os.path.basename(e["path"]))
            continue
        清单 = os.path.join(os.fspath(路径册.针目录()), "清单-补-%s.json" % 天)
        os.makedirs(os.path.dirname(os.path.abspath(清单)), exist_ok=True)
        with open(清单, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"items": 要}, f, ensure_ascii=False, indent=1)
        成, 说 = 生成.建(清单, 要)
        print("     %s %s" % ("成" if 成 else "不成", 说[:80]))
        成数 += len(要) if 成 else 0

    if a.干跑:
        return 3
    print("补标签：这趟建了 %d 枚。跑一遍 针数守卫.py 看还剩几枚。" % 成数)
    return 0


if __name__ == "__main__":
    sys.exit(main())
