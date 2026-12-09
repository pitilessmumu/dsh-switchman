# coding: utf-8
"""诊断：为什么新切出来的页跟真页在「开头/结尾」上不一样。

只读：读轴、读会话日志、算窗口；不写任何文件。
跑法：python .dsh-switchman\tools\_窗口诊断.py
"""
import datetime
import io
import os
import re
import sys

场地 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman"
sys.path.insert(0, os.path.join(场地, "v3", "run"))
import 共用  # noqa: E402
from 共用.册 import 页, 路径  # noqa: E402

天 = "2026-11-12"
轴路 = os.path.join(str(路径.轴正本()), 天 + ".md")
段们, 声明, _原文 = 页._读轴(天, 轴路)
页._起名(段们)
下一段起 = 页._段序(段们)
路, 对 = 页._日志表().取("aef2fa70", None)

print("轴：%s" % 轴路)
print("轴里声明 %s 段，解析出 %d 段" % (声明, len(段们)))
for i, 段 in enumerate(段们):
    print("  %d %s 起 %s 止 %s 下一段起 %s" % (
        i, 段["目录"], 段["起"].strftime("%H:%M:%S"), 段["止"].strftime("%H:%M:%S"),
        next(段们[j]["起"].strftime("%H:%M:%S") for j in [i] if 下一段起.get(i)) if 下一段起.get(i) else "-"))

for 名, 段 in (("05.11-06.10", None), ("09.40-10.45", None), ("10.45-11.28", None), ("06.53-07.25", None)):
    for 段 in 段们:
        if 段["目录"] == 名:
            lo, hi = 页._窗口(对, 段["起"], 段["止"], 下一段起[段们.index(段)], True)
            print("\n%s 窗口 seq %d-%d，对应时间 %s-%s" % (
                名, lo, hi,
                datetime.datetime.fromtimestamp([t for s, t in 对 if s == lo][0] / 1000, 页.TZ).strftime("%H:%M:%S.%f")[:-3],
                datetime.datetime.fromtimestamp([t for s, t in 对 if s == hi][0] / 1000, 页.TZ).strftime("%H:%M:%S.%f")[:-3]))
            行们 = 页._取记录(路, lo, hi)
            print("  记录 %d 条；按 _收 分堆：对话 %d 条" % (len(行们), len(页._收(行们)[0])))
            对话, _思, 别的 = 页._收(行们)
            print("  第一条对话：%s" % (对话[0][2].split("\n")[0] if 对话 else "（无）"))
            if 别的:
                print("  第一条被剔的（别的）：%r" % (别的[0][3][:60],))
