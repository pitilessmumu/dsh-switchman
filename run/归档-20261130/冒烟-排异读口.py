# coding: utf-8
"""冒烟：查看器 / 鸣铃 / 自查 改用名字之后，册里那几个读口还能通。

只读真账（journal / 闸欠账），不写任何东西。
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.abspath(os.path.join(HERE, "..", "v3"))
sys.path.insert(0, V3)
sys.stdout.reconfigure(encoding="utf-8")

from run.共用 import 调, 取  # noqa: E402

st = os.path.join(V3, "run", "..", "..", "sandbox-v3", "state")
st = os.path.abspath(st)
账 = os.path.join(st, "journal.jsonl")
欠 = os.path.join(st, "闸欠账.jsonl")

rs = 调("读排异", 账, 欠)
print("读排异：%d 行；前三个 %s" % (len(rs), [(r["day"], r["start"], r["kind"]) for r in rs[:3]]))
格 = [(r["day"], r["start"]) for r in rs[:5] if r["day"]]
t = 调("数排异", rs, 格)
类 = 取("排异类别")
print("数排异：格子 %d 个 → %s" % (len(格), {k: len(v) for k, v in t.items()}))
print("排异类别：%s" % "/".join(类[k] for k in ("拒", "欠", "欠没记", "闸", "空白", "排异库")))
print("玻璃映射：%r" % (调("玻璃映射", "2026-11-07", "23:53-00:13"),))
