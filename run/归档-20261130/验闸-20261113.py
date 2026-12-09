# coding: utf-8
"""验收第 6 条：段数声明这道闸还在不在。

造一个**声明错**的夹具（头写 9 段、底下 2 行）：
  ① 读轴 照样把 9 和 2 分开报出来（页.py 的判据就是拿这两个数比）；
  ② 核声明 抛 ValueError（写路的闸）；
  ③ 写声明 把它改成 2，读回一致。
再确认：页.py 里「段数对不上」那条判据一个字没动。
"""
import io
import os
import sys
import tempfile

根 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(根)
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

import 共用  # noqa: E402

轴 = 共用.轴册
底 = tempfile.mkdtemp(prefix="段数闸-")
路 = os.path.join(底, "2026-11-12.md")
段们 = [
    "- A 03:00-04:00 [aef2fa70] 做了什么：一",
    "- B 23:50-00:31 [aef2fa70] 做了什么：二（跨零点）",
]
with io.open(路, "w", encoding="utf-8", newline="\n") as f:
    f.write("# 轴 · 2026-11-12\n\n9 段。一段 = 上一次压缩到这一次压缩之间。\n\n" + "\n".join(段们) + "\n")

果 = 轴.读轴("2026-11-12", 路)
print("① 读轴：声明=%r 实际=%d ｜ 页.py 判据「对不上」=%s"
      % (果["声明"], len(果["段"]), bool(果["声明"]) and 果["声明"][0] != len(果["段"])))
try:
    轴.核声明("2026-11-12", 路)
    print("② 核声明：没抛（不对）")
except ValueError as e:
    print("② 核声明：抛了 ValueError —— %s" % e)
改 = 轴.写声明("2026-11-12", 路)
print("③ 写声明：改了=%s 旧=%r 新=%r ｜ 核声明=%d"
      % (改["改"], 改["旧"], 改["新"], 轴.核声明("2026-11-12", 路)))

页源 = io.open(os.path.join(根, ".dsh-switchman", "v3", "run", "共用", "册", "页.py"),
               encoding="utf-8").read()
print("④ 页.py 判据还在：%s" % ("段数对不上：轴里写 %d 段，解析出 %d 段" in 页源))
