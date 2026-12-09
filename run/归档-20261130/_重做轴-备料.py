# coding: utf-8
"""老天重做·备料：给一天，把每一段的「草稿」「老轴行」「新页」摆在一起，落成一个文件。
只读原稿，只写备料文件 .dsh-switchman\轴-重做\<天>.md。用法：python _重做轴-备料.py 2026-11-02
"""
import os, sys, io, re, collections, datetime

工区 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(工区, ".dsh-switchman", "v3", "run"))
from 共用.册 import 段表

TZ = datetime.timezone(datetime.timedelta(hours=8))
草根 = os.path.join(工区, ".dsh-switchman", "axis-work", "segments")
老轴 = os.path.join(工区, ".dsh-switchman", "axis", "正本", "轴")
新页 = os.path.join(工区, ".dsh-switchman", "老天-重切")
出台 = os.path.join(工区, ".dsh-switchman", "轴-重做")

带钟 = re.compile(r"^-\s+([A-Z]{1,3})?\s*(\d{1,2}):(\d{2})(?::(\d{2}))?\s*[-–—~]\s*(\d{1,2}):(\d{2})(?::(\d{2}))?")


def 毫(天, h, m, s=0):
    t = datetime.datetime.strptime(天, "%Y-%m-%d").replace(
        hour=int(h), minute=int(m), second=int(s or 0), tzinfo=TZ)
    return int(t.timestamp() * 1000)


def 读行们(路, 天):
    """回 [(起ms, 止ms, 原文)]。"""
    出 = []
    if not os.path.exists(路):
        return 出
    for l in io.open(路, encoding="utf-8"):
        m = 带钟.match(l)
        if not m:
            continue
        a = 毫(天, m.group(2), m.group(3), m.group(4))
        b = 毫(天, m.group(5), m.group(6), m.group(7))
        if b < a:
            b += 86400000
        出.append((a, b, l.rstrip()))
    return 出


def 主(天):
    段们 = 段表.表(天)
    if not 段们:
        print(天, "没有段")
        return
    稿 = 读行们(os.path.join(草根, 天 + ".md"), 天)
    老 = 读行们(os.path.join(老轴, 天 + ".md"), 天)
    # 页
    页们 = []
    d = os.path.join(新页, 天)
    if os.path.isdir(d):
        for n in sorted(os.listdir(d)):
            p = os.path.join(d, n)
            if os.path.isdir(p):
                字 = sum(len(io.open(os.path.join(p, f), encoding="utf-8").read())
                        for f in os.listdir(p))
                勾 = sum(len(io.open(os.path.join(p, f), encoding="utf-8").read())
                        for f in os.listdir(p) if "对话" in f)
                页们.append((n, 字, 勾))
    出 = ["# %s 轴重做·备料" % 天, ""]
    无稿 = 0

    def 归段(ms):
        """老行的起止只到分钟，会跟段的秒级边界错开几十秒；按「离哪个段的起最近，两分钟内」认。"""
        最 = None
        for s in 段们:
            d = abs(ms - s["起"])
            if 最 is None or d < 最[0]:
                最 = (d, s["号"])
        return 最[1] if 最 and 最[0] <= 120000 else None

    for s in 段们:
        a, b = s["起"], (s["止"] or s["真末"] or s["起"])
        这段稿 = [x for x in 稿 if 归段(x[0]) == s["号"]]
        这段老 = [x for x in 老 if 归段(x[0]) == s["号"]]
        页段 = [p for p in 页们 if p[0].startswith(datetime.datetime.fromtimestamp(a / 1000, TZ).strftime("%H.%M"))]
        出.append("## %s %s-%s [%s]" % (s["号"], s["起字"][11:], (s["止字"][11:] if s["止字"] else "开"), s["壳"]))
        if 页段:
            出.append("页：%s（共 %d 字，对话 %d 字）" % (页段[0][0], 页段[0][1], 页段[0][2]))
        else:
            出.append("页：（还没切）")
        if 这段稿:
            for x in 这段稿:
                出.append("草稿：" + x[2])
        else:
            无稿 += 1
            出.append("草稿：**没有**")
        for x in 这段老:
            出.append("老轴：" + x[2])
        出.append("")
    出.append("---- 这段 %d 段，其中没草稿 %d 段 ----" % (len(段们), 无稿))
    os.makedirs(出台, exist_ok=True)
    路 = os.path.join(出台, 天 + ".md")
    io.open(路, "w", encoding="utf-8").write("\n".join(出))
    print("备料写好", 路, "段", len(段们), "没草稿", 无稿)
    print("字", os.path.getsize(路))


if __name__ == "__main__":
    主(sys.argv[1] if len(sys.argv) > 1 else "2026-11-02")
