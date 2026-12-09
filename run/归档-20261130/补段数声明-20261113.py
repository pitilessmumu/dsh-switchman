# coding: utf-8
"""补 2026-11-05 / 2026-11-07 两天轴的段数声明（2026-11-13）。

只做一件事：调 共用.轴册.写声明（程序里唯一的重算口，从实际段行数算），
再核「除了那个数字，正本其余字节一个没动」。

跑法（任何目录）：
  $env:PYTHONIOENCODING='utf-8'
  python .dsh-switchman\\tools\\补段数声明-20261113.py
"""
import hashlib
import io
import os
import re
import sys

根 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.chdir(根)
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

import 共用  # noqa: E402

声明_re = re.compile(r"(\d+)\s*段")


def 读原样(路):
    return io.open(路, encoding="utf-8", newline="").read()


def sha1(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def 换回首数(新原文, 旧数):
    """把开头第一个「N 段」的数字换回旧的；其余一字不动。"""
    行们 = 新原文.split("\n")
    for i, 行 in enumerate(行们[:6]):
        m = 声明_re.search(行)
        if m:
            行们[i] = 行[:m.start(1)] + str(旧数) + 行[m.end(1):]
            return "\n".join(行们)
    return 新原文


for 天 in ("2026-11-05", "2026-11-07"):
    路 = 共用.轴册.轴路(天)
    前文 = 读原样(路)
    前 = 共用.轴册.读轴(天)
    声前 = 前["声明"][0] if 前["声明"] else None
    实际前 = len(前["段"])
    果 = 共用.轴册.写声明(天)
    后文 = 读原样(路)
    后 = 共用.轴册.读轴(天)
    声后 = 后["声明"][0] if 后["声明"] else None
    实际后 = len(后["段"])
    字节未动 = (换回首数(后文, 声前) == 前文) if 果["改"] else (后文 == 前文)
    print("%s：改前 声明=%r 实际=%d｜改后 声明=%r 实际=%d｜改了=%s｜其余字节未动=%s"
          % (天, 声前, 实际前, 声后, 实际后, 果["改"], 字节未动))
    print("          sha1 %s → %s（%d 字节 → %d 字节）"
          % (sha1(前文), sha1(后文), len(前文.encode("utf-8")), len(后文.encode("utf-8"))))
    if not 字节未动:
        print("          !! 除声明外还有字节变了，停")
        sys.exit(1)
    if 声后 != 实际后:
        print("          !! 声明跟实际仍不一致，停")
        sys.exit(1)

print("两天都补完了。")
