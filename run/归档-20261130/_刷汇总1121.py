# coding: utf-8
"""2026-11-21 派生件收口：汇总页 记忆\\轴.md 的当天一节按正本重铺；视图从正本刷新。

只动 2026-11-21 这一节；别的日子一个字节不碰。
"""
import io
import os
import sys

天 = "2026-11-21"
会话 = "aef2fa70"
根 = os.path.join(".dsh-switchman", "axis", "正本")
正本路 = os.path.join(根, "轴", "%s.md" % 天)

from 模块 import 写轴  # noqa: E402


def _读文本(路):
    with io.open(路, encoding="utf-8", newline="") as f:
        return f.read()


def main():
    # 一、正本这一天的段行（正本顺序，原样）
    轴行 = []
    for l in _读文本(正本路).splitlines():
        m = 写轴.RE_LINE.match(l)
        if m and m.group(3) == 会话:
            轴行.append(l)
    if len(轴行) != 7:
        print("停：正本里认出的段行是 %d 行，不是 7" % len(轴行))
        return 2

    # 二、汇总页：只换当天这一节
    主轴路 = str(写轴._主轴路(根))
    行们 = _读文本(主轴路).splitlines()
    i = [k for k, l in enumerate(行们) if l.strip() == "## " + 天]
    if len(i) != 1:
        print("停：汇总页里「## %s」命中 %d 次" % (天, len(i)))
        return 2
    i = i[0]
    j = len(行们)
    for k in range(i + 1, len(行们)):
        if 行们[k].startswith("## "):
            j = k
            break
    新们 = 行们[:i] + ["## " + 天, ""] + 轴行 + 行们[j:]
    文 = "\n".join(新们).rstrip("\n") + "\n"
    写轴._原子写(主轴路, 文)

    # 三、视图从正本刷新（生成物）
    视图话 = 写轴._刷视图(根)

    # 四、核：汇总页那一节逐行等于正本段行；视图逐字节等于正本
    回 = _读文本(主轴路).splitlines()
    i2 = [k for k, l in enumerate(回) if l.strip() == "## " + 天][0]
    节 = []
    for k in range(i2 + 1, len(回)):
        if 回[k].startswith("## "):
            break
        if 写轴.RE_LINE.match(回[k]):
            节.append(回[k])
    if 节 != 轴行:
        print("停：汇总页这一节跟正本不一致（%d 行 vs %d 行）" % (len(节), len(轴行)))
        for a, b in zip(节, 轴行):
            if a != b:
                print("  汇总 ", a[:40])
                print("  正本 ", b[:40])
                break
        return 9
    视图路 = os.path.join("记忆", "轴", "%s.md" % 天)
    if _读文本(视图路) != _读文本(正本路):
        print("停：视图跟正本不是逐字节一样")
        return 9
    print("汇总页当天一节已按正本重铺：%d 行；视图已刷（%s）；视图与正本逐字节一致" % (len(节), 视图话))
    for l in 轴行:
        print("  " + l[:50])
    return 0


if __name__ == "__main__":
    sys.exit(main())
