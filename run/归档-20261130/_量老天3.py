# coding: utf-8
"""老天第三量：把轴行的形状数清，再按时间映射到现在的段。只读。"""
import os, re, sys, io, collections, datetime

工区 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(工区, ".dsh-switchman", "v3", "run"))
from 共用.册 import 段表

轴根 = os.path.join(工区, ".dsh-switchman", "axis", "正本", "轴")
记根 = os.path.join(工区, "记忆")
TZ = datetime.timezone(datetime.timedelta(hours=8))

# 号 + 任意时间写法
钟行 = re.compile(r"^-\s+([A-Z]+)\s+(\d{1,2}):(\d{2})(?::(\d{2}))?\s*[-–—~]\s*(\d{1,2}):(\d{2})(?::(\d{2}))?")
记号 = re.compile(r"^-\s+\[[^\]]*\]")
页名 = re.compile(r"^(\d{2})\.(\d{2})-(\d{2})\.(\d{2})")

行们 = 段表.表()
按天 = collections.OrderedDict()
for r in 行们:
    按天.setdefault(r["天"], []).append(r)

def 毫(天, h, m, s=0, 次日=False):
    t = datetime.datetime.strptime(天, "%Y-%m-%d").replace(
        hour=int(h), minute=int(m), second=int(s), tzinfo=TZ)
    if 次日:
        t += datetime.timedelta(days=1)
    return int(t.timestamp() * 1000)

形状 = collections.Counter()
总 = 落 = 0
落不进 = []
段配 = collections.Counter()
段字 = collections.Counter()
页总 = 页落 = 页外 = 0
页外例 = []
轴天 = sorted(f[:-3] for f in os.listdir(轴根)
             if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.md$", f))

for 天 in 轴天:
    段们 = 按天.get(天)
    if not 段们:
        形状["整天没段：" + 天] += 0
    for 句 in io.open(os.path.join(轴根, 天 + ".md"), encoding="utf-8"):
        句 = 句.rstrip("\n")
        if not 句.startswith("- "):
            continue
        m = 钟行.match(句)
        if not m:
            形状["记号/无钟" if 记号.match(句) else "其它"] += 1
            continue
        号, h1, m1, s1, h2, m2, s2 = m.groups()
        形状["秒" if s1 else "分"] += 1
        总 += 1
        if not 段们:
            落不进.append((天, 号, "%s:%s" % (h1, m1), "这天没段"))
            continue
        起 = 毫(天, h1, m1, s1 or 0)
        if 起 < 段们[0]["起"]:
            起 += 86400000
        try:
            s = 段表.找段(天, 起)
            落 += 1
            段配[(天, s["号"])] += 1
            段字[(天, s["号"])] += len(句)
        except ValueError:
            错过 = sum(1 for r in 段们 if r["起"] > 起)
            落不进.append((天, 号, "%s:%s" % (h1, m1),
                       "早于首段" if 错过 == len(段们) else "段外"))

for 天 in 按天:
    天路 = os.path.join(记根, 天)
    if not os.path.isdir(天路):
        continue
    for f in os.listdir(天路):
        if not os.path.isdir(os.path.join(天路, f)):
            continue
        pm = 页名.match(f)
        if not pm:
            continue
        页总 += 1
        h1, m1 = pm.group(1), pm.group(2)
        起 = 毫(天, h1, m1)
        段们 = 按天[天]
        if 起 < 段们[0]["起"]:
            起 += 86400000
        try:
            段表.找段(天, 起)
            页落 += 1
        except ValueError:
            页外 += 1
            if len(页外例) < 8:
                页外例.append((天, f))

有行段 = len({k for k in 段配})
无行段 = len(行们) - 有行段
多行段 = [k for k, v in 段配.items() if v > 1]
字多 = [k for k, v in 段字.items() if v > 2400]

头 = []
头.append("轴行形状：%s" % dict(形状))
头.append("带钟的轴行 %d，按时间落得进段 %d，落不进 %d" % (总, 落, 总 - 落))
头.append("   落不进样例：%s" % (落不进[:8],))
头.append("段 %d：有行 %d，无行 %d，吃多行的段 %d，老字超 2400 的段 %d" % (
    len(行们), 有行段, 无行段, len(多行段), len(字多)))
头.append("字最多的五段：%s" % (sorted(段字.items(), key=lambda x: -x[1])[:5],))
头.append("页 %d：落得进段 %d，落不进 %d，样例 %s" % (页总, 页落, 页外, 页外例))
头.append("无段的天：%s" % [d for d in 轴天 if d not in 按天])
for d in ("2026-11-02", "2026-11-04"):
    if d in 按天:
        头.append("%s 首段 %s 末段止 %s" % (d, 按天[d][0]["起字"], 按天[d][-1]["止字"]))
print("\n".join(头))
io.open(os.path.join(工区, ".dsh-switchman", "run", "_量老天3.out.txt"), "w",
        encoding="utf-8").write("\n".join(头) + "\n")
