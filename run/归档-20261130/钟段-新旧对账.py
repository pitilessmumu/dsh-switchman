# -*- coding: utf-8 -*-
"""新旧两条取拍路对一遍：按段（新）vs 按天（旧）—— 2026-11-18 第十五件收尾。

普通段（不跨零点）两边该一模一样；跨零点段新路该多出零点之后那些拍。
只读，不写任何账。
"""
import datetime
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
TZ8 = datetime.timezone(datetime.timedelta(hours=8))

from 共用.册 import 段表          # noqa: E402
from 模块.写轴 import 轴本体       # noqa: E402

mod = 轴本体._clock()


def 底毫(天):
    return int(datetime.datetime.strptime(天, "%Y-%m-%d").replace(tzinfo=TZ8).timestamp() * 1000)


同 = 多 = 少 = 0
行们 = []
for 天 in ("2026-11-17", "2026-11-18"):
    行们 += 段表.表(天=天)

for 行 in 行们:
    天, sid = 行["天"], 行["壳"]
    拍 = mod.拍们(根, sid, int(行["起"]), int(行["止"]) if 行["止"] is not None else None)
    if len(拍) < 2:
        print("%s %s 拍不足两拍（%d），两边都该回老路" % (天, 行["号"], len(拍)))
        continue
    底 = 底毫(天)
    起秒 = (拍[0][0] - 底) // 1000
    上界 = 轴本体.段上界([], sid, 轴本体.hms(起秒), cwd=根, day=天)
    新 = 轴本体.钟段((mod, 根, 天, sid), 轴本体.hms(起秒), 上界)
    旧拍 = mod.ticks_between(根, 天, sid, 起秒, (上界 - 1) if 上界 else None)
    旧 = [(旧拍[0][0], 旧拍[-1][0], len(旧拍))] if len(旧拍) >= 2 else None
    if 新 == 旧:
        同 += 1
        continue
    n新 = 新[0][2] if 新 else 0
    n旧 = 旧[0][2] if 旧 else 0
    if n新 > n旧:
        多 += 1
        print("%s %s 新路多 %d 拍：%s → 新末 %s / 旧末 %s"
              % (天, 行["号"], n新 - n旧, 轴本体.hms(起秒),
                 轴本体.hms(新[0][1]) if 新 else "-", 轴本体.hms(旧[0][1]) if 旧 else "-"))
    else:
        少 += 1
        print("✘ %s %s 新路少了 %d 拍（新 %r / 旧 %r）" % (天, 行["号"], n旧 - n新, 新, 旧))

print("共 %d 段：一样 %d、新路多 %d（跨零点该多）、新路少 %d" % (len(行们), 同, 多, 少))
raise SystemExit(1 if 少 else 0)
