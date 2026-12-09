# coding: utf-8
"""老天第二问：老轴行、老页能不能按时间落进现在的段？落不进的有多少？
只读，明细落 _量老天2.out.txt。
"""
import os, re, sys, io, collections

工区 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(工区, ".dsh-switchman", "v3", "run"))
from 共用.册 import 段表

轴根 = os.path.join(工区, ".dsh-switchman", "axis", "正本", "轴")
记根 = os.path.join(工区, "记忆")
页名 = re.compile(r"^(\d{2})\.(\d{2})-(\d{2})\.(\d{2})")
行名 = re.compile(r"^-\s+([A-Z]+)\s+(\d{2}):(\d{2})-(\d{2}):(\d{2})")

行们 = 段表.表()
按天 = collections.OrderedDict()
for 行 in 行们:
    按天.setdefault(行["天"], []).append(行)

def 毫(天, h, m, 次日=False):
    import datetime
    t = datetime.datetime.strptime(天 + " %s:%s" % (h, m), "%Y-%m-%d %H:%M")
    if 次日:
        t += datetime.timedelta(days=1)
    return int(t.replace(tzinfo=datetime.timezone(datetime.timedelta(hours=8))).timestamp() * 1000)

明细 = []
总行 = 总落 = 0
落不进 = []
段配行 = collections.Counter()
段字 = collections.Counter()
多天页落不进 = []

for 天 in 按天:
    段们 = 按天[天]
    路 = os.path.join(轴根, 天 + ".md")
    行数 = 落数 = 字 = 0
    if os.path.exists(路):
        with io.open(路, encoding="utf-8") as f:
            for 句 in f.read().splitlines():
                m = 行名.match(句)
                if not m:
                    continue
                行数 += 1
                号, h1, m1, h2, m2 = m.groups()
                起 = 毫(天, h1, m1)
                if 起 < 段们[0]["起"]:
                    起 += 86400000
                try:
                    s = 段表.找段(天, 起)
                    落数 += 1
                    段配行[(天, s["号"])] += 1
                    段字[(天, s["号"])] += len(句)
                except ValueError:
                    落不进.append((天, 号, "%s:%s-%s:%s" % (h1, m1, h2, m2), "段外"))
    # 页
    天路 = os.path.join(记根, 天)
    页落 = 页外 = 0
    if os.path.isdir(天路):
        for f in os.listdir(天路):
            全 = os.path.join(天路, f)
            if not os.path.isdir(全):
                continue
            pm = 页名.match(f)
            if not pm:
                continue
            h1, m1, h2, m2 = pm.groups()
            起 = 毫(天, h1, m1)
            if 起 < 段们[0]["起"]:
                起 += 86400000
            try:
                段表.找段(天, 起)
                页落 += 1
            except ValueError:
                页外 += 1
                if len(多天页落不进) < 10:
                    多天页落不进.append((天, f))
    总行 += 行数
    总落 += 落数
    明细.append("%s 轴行%d 落段%d 段数%d 无行段%d 页落%d 页外%d" % (
        天, 行数, 落数, len(段们), len(段们) - len({k[1] for k in 段配行 if k[0] == 天}),
        页落, 页外))

无行段 = [(天, len(段们) - len({k[1] for k in 段配行 if k[0] == 天})) for 天 in 按天]
合并段 = [(k[0], k[1], v) for k, v in 段配行.items() if v > 1]
字多 = [(k[0], k[1], v) for k, v in 段字.items() if v > 2200]

头 = []
头.append("老轴行 %d，按时间落得进段 %d（%.0f%%），落不进 %d" % (总行, 总落, 100.0 * 总落 / max(总行, 1), 总行 - 总落))
头.append("段共 %d，一个老行都没有的段 %d" % (len(行们), sum(x[1] for x in 无行段)))
头.append("吃两个以上老行的段 %d：%s" % (len(合并段), 合并段[:10]))
头.append("老行文字合计超 2200 字的段 %d：%s" % (len(字多), 字多[:10]))
头.append("落不进的老行样例：%s" % (落不进[:10],))
头.append("页落不进的样例：%s" % (多天页落不进,))
头.append("11-03 有没有段：%s" % ("有" if "2026-11-03" in 按天 else "没有"))

文 = "\n".join(头) + "\n---- 按天 ----\n" + "\n".join(明细) + "\n"
io.open(os.path.join(工区, ".dsh-switchman", "run", "_量老天2.out.txt"), "w", encoding="utf-8").write(文)
print("\n".join(头))
