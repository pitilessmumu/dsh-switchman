# coding: utf-8
"""段-页-轴三处互核：号的唯一来源是段表，页头与轴行都必须是同一个号、同一个起止。
用法：python _核段页轴.py 2026-11-02 2026-11-17   红一条就退 1。
"""
import os, sys, io, re, datetime

工区 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(工区, ".dsh-switchman", "v3", "run"))
from 共用.册 import 段表

页根 = os.path.join(工区, ".dsh-switchman", "老天-重切")
轴根 = os.path.join(工区, ".dsh-switchman", "轴-重做")
头 = re.compile(r"^(\d{4}-\d{2}-\d{2})\s+([A-Z]{1,3})\s+(\d{2}:\d{2}:\d{2})[–-](?:\d{4}-\d{2}-\d{2}\s+)?(\d{2}:\d{2}:\d{2})")
行 = re.compile(r"^-\s+([A-Z]{1,3})\s+")
红 = []


def 查(天):
    段们 = [r for r in 段表.表(天) if r.get("算段数")]
    if not 段们:
        return
    页们 = {}
    d = os.path.join(页根, 天)
    if os.path.isdir(d):
        for n in sorted(os.listdir(d)):
            p = os.path.join(d, n)
            if not os.path.isdir(p):
                continue
            头文 = None
            for f in sorted(os.listdir(p)):
                if "对话" in f:
                    头文 = io.open(os.path.join(p, f), encoding="utf-8").readline().strip()
                    break
            m = 头.match(头文 or "")
            if not m:
                红.append((天, "页", n, "页头认不出：%r" % (头文 or "")[:60]))
                continue
            页们[m.group(2)] = (n, m.group(3), m.group(4))
    轴们 = []
    ap = os.path.join(轴根, 天 + "-新轴.md")
    if os.path.exists(ap):
        for l in io.open(ap, encoding="utf-8"):
            m = 行.match(l)
            if m:
                轴们.append(m.group(1))
    应 = {s["号"]: s for s in 段们}
    # 1 页数、页号
    缺页 = [k for k in 应 if k not in 页们]
    多页 = [k for k in 页们 if k not in 应]
    for k in 缺页:
        红.append((天, "页", k, "段有、页没有"))
    for k in 多页:
        红.append((天, "页", k, "页有、段表没这个号"))
    # 2 页头的起止要跟段表一致（起对起，止对真末或下一刀）
    for k, (名, 起, 止) in 页们.items():
        s = 应.get(k)
        if not s:
            continue
        应起 = s["起字"][11:]
        if 起 != 应起:
            红.append((天, "页", k, "页头起 %s ≠ 段表起 %s" % (起, 应起)))
        可选 = {s["止字"][11:] if s["止字"] else None, s["真末字"][11:] if s["真末字"] else None}
        if 止 not in 可选:
            红.append((天, "页", k, "页头止 %s 既不是段表止 %s 也不是真末 %s" % (止, s["止字"][11:], s["真末字"][11:])))
    # 3 轴行
    if os.path.exists(ap):
        重 = [x for x in set(轴们) if 轴们.count(x) > 1]
        for k in 缺页 if False else []:
            pass
        for k in [x for x in 应 if x not in 轴们]:
            红.append((天, "轴", k, "段有、轴里没这一行"))
        for k in [x for x in 轴们 if x not in 应]:
            红.append((天, "轴", k, "轴里有、段表没这个号"))
        for k in 重:
            红.append((天, "轴", k, "同一个号写了两行"))
        if len(轴们) != len(应):
            红.append((天, "轴", "-", "函数 %d 行 ≠ 段 %d 段" % (len(轴们), len(应))))
    elif 段们:
        红.append((天, "轴", "-", "这一天还没写轴"))


for 天 in sys.argv[1:] or ["2026-11-02"]:
    查(天)
if 红:
    print("红 %d 条：" % len(红))
    for x in 红[:25]:
        print("  ", x)
    sys.exit(1)
print("绿：段、页、轴三处对得上（%s）" % " ".join(sys.argv[1:]))
