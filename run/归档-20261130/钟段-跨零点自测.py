# -*- coding: utf-8 -*-
"""跨零点那一段的钟账自测（2026-11-18 第十五件收尾）。

拿真段表里的跨零点段（11-17 K 段：23:17 起、次日 00:33 止）核这三件：
  ①段上界 认段表的止（秒数超过 86400，不是按天截到 23:59）
  ②钟段 收得全（末拍是次日凌晨那一拍，不是零点前一拍）
  ③核段头 拿「跨零点」的段头能认出对齐

只写自己的账：建壳只写 state/clock/壳/，别的不碰。
"""
import datetime
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
TZ8 = datetime.timezone(datetime.timedelta(hours=8))

from 共用.册 import 段表          # noqa: E402
from 模块.写轴 import 轴本体       # noqa: E402


def hms(sec):
    return 轴本体.hms(sec)


def 底毫(天):
    return int(datetime.datetime.strptime(天, "%Y-%m-%d").replace(tzinfo=TZ8).timestamp() * 1000)


def 毫字(ms):
    return datetime.datetime.fromtimestamp(ms / 1000, TZ8).strftime("%Y-%m-%d %H:%M:%S")


行们 = [r for r in 段表.表(天="2026-11-17") if r["止"] is not None]
跨 = []
for r in 行们:
    if 毫字(r["止"])[:10] != r["天"]:
        跨.append(r)
print("11-17 段数 %d，跨零点 %d 段" % (len(行们), len(跨)))
if not 跨:
    print("没有跨零点的段可测（退 1）")
    raise SystemExit(1)

行 = 跨[0]
天, sid = 行["天"], 行["壳"]
print("测这一段：%s %s  %s → %s（段表号 %s）"
      % (行["号"], sid, 行["起字"], 行["止字"], 行["号"]))

mod = 轴本体._clock()
print("钟索引可用：%r" % (mod is not None))
目, 总, 可 = mod.建壳(根, sid, dsh_home=os.path.expanduser("~/.dsh"))
print("建壳：可用=%r 拍数=%d" % (可, 总))

拍 = mod.拍们(根, sid, int(行["起"]), int(行["止"]))
print("这一段拍数 %d，首 %s，末 %s"
      % (len(拍), 毫字(拍[0][0]) if 拍 else "-", 毫字(拍[-1][0]) if 拍 else "-"))
if len(拍) < 2:
    print("拍不足两拍（退 1）")
    raise SystemExit(1)

底 = 底毫(天)
起秒 = (拍[0][0] - 底) // 1000
上界 = 轴本体.段上界([], sid, hms(起秒), cwd=根, day=天)
print("起 %s（第 %d 秒）· 段上界 %s（第 %d 秒）· 段表止该是 %d 秒"
      % (hms(起秒), 起秒, hms(上界), 上界, (int(行["止"]) - 底) // 1000))

ctx = 轴本体.clock_setup(根, sid, 天)
段 = 轴本体.钟段(ctx, hms(起秒), 上界)
末 = hms(段[0][1]) if 段 else ""
print("钟段：%r" % (段,))
print("钟段末拍 %s，这一段末拍该是 %s" % (末, 毫字(拍[-1][0])))

线 = "- %s %s-%s [%s] ｜做了什么：x｜聊了什么：y｜停在哪：z" % (行["号"], hms(起秒), 末, sid)
好, 差 = 轴本体.核段头(线, 根, sid, 天, 上界)
print("核段头：%r %r" % (好, 差))

坏 = 0
if 上界 <= 86400:
    print("✘ 段上界被按天截了（%d 秒）" % 上界)
    坏 += 1
if 末[:5] != 毫字(拍[-1][0])[11:16]:
    print("✘ 钟段末拍跟真末拍对不上")
    坏 += 1
if not 好:
    print("✘ 核段头不认这个跨零点的段头")
    坏 += 1
print("结论：%s" % ("📕 有问题 %d 处" % 坏 if 坏 else "📗 跨零点这一段三处都对"))
raise SystemExit(1 if 坏 else 0)
