# coding: utf-8
"""2026-11-21 轴行重排：一次只把一行行首的号换掉，落盘仍只走 写正本。

用法：python .dsh-switchman\\run\\_轴改号1121.py <旧号> <新号>
"""
import io
import os
import re
import sys

天 = "2026-11-21"
会话 = "aef2fa70"
根 = os.path.join(".dsh-switchman", "axis", "正本")
路 = os.path.join(根, "轴", "%s.md" % 天)

from 模块 import 写轴  # noqa: E402


def _读():
    with io.open(路, encoding="utf-8", newline="") as f:
        return f.read().splitlines()


def main(旧号, 新号):
    行 = _读()
    命中 = []
    for i, l in enumerate(行):
        m = 写轴.RE_LINE.match(l)
        if m and m.group(3) == 会话 and 写轴._读号(l) == 旧号:
            命中.append(i)
    if len(命中) != 1:
        print("停：命中 %d 行（旧号 %s），不猜" % (len(命中), 旧号))
        return 2
    i = 命中[0]
    旧行 = 行[i]
    m = re.match(r"^- ([A-Za-z]{1,2}) ", 旧行)
    if not m or m.group(1).upper() != 旧号:
        print("停：这一行的号拆不出来：%s" % 旧行[:40])
        return 2
    新行 = "- " + 新号 + 旧行[m.end(1):]
    新们 = list(行)
    新们[i] = 新行
    文 = "\n".join(新们) + "\n"

    # 先过位置守卫预检（跟 写正本 里那道同一套），不过就不写
    许, 门后, 门因 = 写轴.共用.调("验金字塔", 新们, None, 天)
    if not 许:
        print("停：位置守卫预检不过：%s" % ("；".join(门因) or "没给理由"))
        return 6
    if list(门后) != 新们:
        差 = [j + 1 for j in range(len(新们)) if j < len(门后) and 门后[j] != 新们[j]]
        print("停：位置守卫要动别的行（第 %s 行），这一趟不写" % "、".join(map(str, 差)))
        return 6

    落 = {}
    起 = 写轴._行起(新行)
    止 = 写轴._行止(新行)
    房钩 = lambda 天_, 行们_: 写轴._门房看(天_, 会话, 起, 止, "", 根)  # noqa: E731
    码, 话, 备份 = 写轴._写(路, 文, 落, 房钩, 写轴._四格发号)
    print("写正本 码=%s 话=%s" % (码, 话))
    if 码:
        return 码

    # 一步一核：回读，除了第 i 行，其余行一个字节都不许动
    回 = _读()
    if len(回) != len(行):
        print("停：回读行数变了 %d -> %d" % (len(行), len(回)))
        return 9
    异 = [k for k in range(len(行)) if 回[k] != 行[k]]
    if 异 != [i]:
        print("停：回读动过的行是 %s，期望只有第 %d 行；不继续" % (异, i + 1))
        return 9
    新号们 = []
    for l in 回:
        mm = 写轴.RE_LINE.match(l)
        if mm and mm.group(3) == 会话:
            号 = 写轴._读号(l)
            if 号:
                新号们.append(号)
    if len(新号们) != len(set(新号们)):
        print("停：回读后有重号 %s" % 新号们)
        return 9
    print("回读：第 %d 行 %s -> %s；其余行未动；当日号 %s"
          % (i + 1, 旧号, 写轴._读号(回[i]), ",".join(新号们)))
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("用法：_轴改号1121.py <旧号> <新号>")
        sys.exit(2)
    sys.exit(main(sys.argv[1].upper(), sys.argv[2].upper()))
