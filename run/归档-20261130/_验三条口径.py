# coding: utf-8
"""只读校验：一天一份轴正本对段表的口径（号序列、起止、行首日期、壳、单行）。

用法：
    python .dsh-switchman\\run\\_验三条口径.py [天 ...]
不给天就验 2026-11-01 到 2026-11-17。

只读正本，不写盘、不刷视图。退出码：全绿 0，有红 1。
判据：
  · 号行 = 以 `- ` 开头、紧跟 1-2 个大写字母的行；没挂号的行单独计数，不算错。
  · 号序列从 A 起、连续、无重复，条数等于段表段数（末尾未收口那段允许没有）。
  · 每条第 i 个号的起止＝段表第 i 段的起字/止字的 HH:MM:SS。
  · 号后紧跟日期算红；`[xxxxxxxx]` 要等于段表壳的前八位。
  · 一条内容不许拆成两行（含行内嵌 \\r）。
"""
import argparse
import datetime
import io
import os
import re
import sys

工作区 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(工作区, ".dsh-switchman", "v3", "run"))
from 共用.册 import 段表  # noqa: E402

轴根 = os.path.join(工作区, ".dsh-switchman", "axis", "正本", "轴")

号行_re = re.compile(r"^- ([A-Z]{1,2})(?=\s)")
日期_re = re.compile(r"^- [A-Z]{1,2}\s+\d{4}-\d{2}-\d{2}")
起止_re = re.compile(r"(?<!\d)(\d{2}:\d{2}:\d{2})-(\d{2}:\d{2}:\d{2})(?!\d)")
壳_re = re.compile(r"\[([0-9a-fA-F]{8})\]")


def _号(序):
    """0 → A，25 → Z，26 → AA（跟段表同一个编法）。"""
    字 = ""
    序 += 1
    while 序:
        序, 余 = divmod(序 - 1, 26)
        字 = chr(ord("A") + 余) + 字
    return 字


def 读行(天):
    """回 (行们, 内嵌 CR 的行号)。行尾的 CRLF 只去 CR，不动正文。"""
    路 = os.path.join(轴根, 天 + ".md")
    with io.open(路, encoding="utf-8", newline="") as fh:
        原文 = fh.read()
    行们, 嵌CR = [], []
    for i, l in enumerate(原文.split("\n")):
        if l.endswith("\r"):
            l = l[:-1]
        elif "\r" in l:
            嵌CR.append(i)
        行们.append(l)
    return 行们, 嵌CR


def 验一天(天):
    路 = os.path.join(轴根, 天 + ".md")
    if not os.path.isfile(路):
        return ["正本不存在：%s" % 路], "红", 0, 0, 1, 0, 0, 0, None

    行们, 嵌CR = 读行(天)
    号行们 = [(i, l, 号行_re.match(l).group(1)) for i, l in enumerate(行们) if 号行_re.match(l)]
    号们 = [x[2] for x in 号行们]
    无号数 = sum(1 for l in 行们 if l.startswith("- ") and not 号行_re.match(l))
    段们 = 段表.表(天)

    红 = []

    # 一、号序列：从 A 起、连续、无重复
    序红 = False
    for i, 号 in enumerate(号们):
        应 = _号(i)
        if 号 != 应:
            红.append("号序列：第 %d 条应为 %s，实为 %s" % (i + 1, 应, 号))
            序红 = True
            break

    # 段表末尾那段还没收口（止字为空）时，轴里允许没有这一行
    尾 = None
    if 段们 and not 段们[-1]["止字"] and len(号行们) == len(段们) - 1:
        尾 = 段们[-1]
    应数 = len(段们) - (1 if 尾 else 0)
    if len(号行们) != 应数 and not 序红:
        if len(段们) == 0:
            红.append("号序列：轴 %d 条 ≠ 段表 0 段（多出 %s，起止无对应段）"
                     % (len(号们), "、".join(号们) or "无"))
        else:
            红.append("号序列：轴 %d 条 ≠ 段表 %d 段" % (len(号行们), len(段们)))
    elif len(号行们) > 应数:
        红.append("号序列：轴 %d 条 ≠ 段表 %d 段（多出 %s）"
                 % (len(号行们), len(段们), "、".join(号们[应数:])))

    # 二、起止 + 四、壳：按位置对段表
    for i, 段 in enumerate(段们):
        if i >= len(号行们):
            if 尾 is not None and 段 is 尾:
                continue
            红.append("起止：%s 段表有、轴里没有这一行" % 段["号"])
            continue
        l = 号行们[i][1]
        应起 = 段["起字"][11:19] if 段["起字"] else ""
        应止 = 段["止字"][11:19] if 段["止字"] else ""
        tm = 起止_re.search(l)
        if not tm:
            红.append("起止：%s 行头里没有 HH:MM:SS-HH:MM:SS" % 段["号"])
        else:
            实起, 实止 = tm.group(1), tm.group(2)
            if 实起 != 应起 or (应止 and 实止 != 应止):
                红.append("起止：%s 轴 %s-%s，段表 %s-%s"
                         % (段["号"], 实起, 实止, 应起, 应止 or "（未收口）"))
        km = 壳_re.search(l)
        应壳 = (段["壳"] or "")[:8].lower()
        if not km:
            红.append("壳：%s 行里没有 [8 位壳]" % 段["号"])
        elif km.group(1).lower() != 应壳:
            红.append("壳：%s 轴 [%s]，段表 [%s]" % (段["号"], km.group(1).lower(), 应壳))

    # 三、行首不许带日期
    for i, l, 号 in 号行们:
        if 日期_re.match(l):
            红.append("行首日期：第 %d 条（%s）号后紧跟日期" % (i + 1, 号))

    # 五、单行：号行后紧跟的非空行不以 `- ` 或 `#` 开头 = 内容被拆成两行
    序到号 = {i: 号 for i, l, 号 in 号行们}
    for idx, 号 in 序到号.items():
        if idx + 1 < len(行们):
            后 = 行们[idx + 1]
            if 后.strip() and not 后.startswith("- ") and not 后.startswith("#"):
                红.append("断行：第 %d 条（%s）后面紧跟一行不以 - 开头" % (idx + 1, 号))
    for idx in 嵌CR:
        if idx in 序到号:
            红.append("断行：第 %d 条（%s）行内有单独的 \\r" % (idx + 1, 序到号[idx]))

    日期红 = sum(1 for m in 红 if m.startswith("行首日期："))
    壳红 = sum(1 for m in 红 if m.startswith("壳："))
    断行红 = sum(1 for m in 红 if m.startswith("断行："))
    结论 = "红" if 红 else "绿"
    return 红, 结论, len(号行们), len(段们), 日期红, 壳红, 断行红, 无号数, 尾


def main(argv=None):
    ap = argparse.ArgumentParser(description="只读校验轴正本对段表的口径")
    ap.add_argument("天", nargs="*", help="2026-11-01 这种；不给就验 11-01 到 11-17")
    a = ap.parse_args(argv)
    天们 = a.天 or [(datetime.date(2026, 11, 1) + datetime.timedelta(days=i)).isoformat()
                    for i in range(17)]

    绿数 = 0
    红数 = 0
    for 天 in 天们:
        红, 结论, n, m, 日期红, 壳红, 断行红, 无号数, 尾 = 验一天(天)
        print("%s 号 %d/%d 行首日期 %d 处 壳不符 %d 处 断行 %d 处 → %s"
              % (天, n, m, 日期红, 壳红, 断行红, 结论))
        if 无号数:
            print("  无号行 %d 条（单独计数，不计入号序列）" % 无号数)
        for msg in 红:
            print("  " + msg)
        if 尾 is not None:
            print("  尾巴未收口：段表 %s 段（起 %s）止字为空，轴里没有这一行（不算红）"
                  % (尾["号"], 尾["起字"]))
        if 红:
            红数 += 1
        else:
            绿数 += 1

    print("合计：%d 天，绿 %d，红 %d" % (len(天们), 绿数, 红数))
    return 1 if 红数 else 0


if __name__ == "__main__":
    raise SystemExit(main())
