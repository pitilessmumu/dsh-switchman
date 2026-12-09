# -*- coding: utf-8 -*-
"""钟合一之后：11-16→11-17 那三小时还在不在（原来按天切，两边都没有）。

只读 state/clock/壳/，不碰别的。
"""
import datetime
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
TZ8 = datetime.timezone(datetime.timedelta(hours=8))
from 模块.写轴 import 轴本体     # noqa: E402

mod = 轴本体._clock()
壳目录 = mod.壳目录(根)
壳们 = sorted(os.path.splitext(n)[0] for n in os.listdir(壳目录) if n.endswith(".txt"))
print("壳文件 %d 份：%s" % (len(壳们), "、".join(壳们[:6]) + ("…" if len(壳们) > 6 else "")))
总块 = 总拍 = 0
for s in 壳们:
    块 = mod._读壳(根, s)
    总块 += len(块)
    总拍 += sum(len(b["拍"]) for b in 块.values())
print("块 %d 个，拍 %d" % (总块, 总拍))


def 毫(字):
    return int(datetime.datetime.strptime(字, "%Y-%m-%d %H:%M:%S").replace(tzinfo=TZ8).timestamp() * 1000)


def 字(ms):
    return datetime.datetime.fromtimestamp(ms / 1000, TZ8).strftime("%Y-%m-%d %H:%M:%S")


# 11-16 21:09:36 之后 → 11-17 00:11:23 之前，原来按天切这一段两边空白
甲, 乙 = 毫("2026-11-16 21:09:36"), 毫("2026-11-17 00:11:23")
得 = [t for s in 壳们 for t in mod.拍们(根, s, 甲, 乙)]
print("11-16 21:09:36 → 11-17 00:11:23 之间：%d 拍" % len(得))
if 得:
    print("  首 %s  末 %s" % (字(得[0][0]), 字(得[-1][0])))
    from collections import Counter
    print("  按壳：%s" % dict(Counter(1 for _ in 得)) if False else
          "  按壳：%s" % {s: len(mod.拍们(根, s, 甲, 乙)) for s in 壳们 if mod.拍们(根, s, 甲, 乙)})
raise SystemExit(0)
