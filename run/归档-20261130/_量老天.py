# coding: utf-8
"""只读量「老天」的规模：段表几天几段、页几个、轴几行、多少段在轴里找不到行。
不写任何东西，只印数字（明细落盘到 .dsh-switchman\run\_量老天.out.txt）。
"""
import os, re, sys, io, collections

工区 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(工区, ".dsh-switchman", "v3", "run"))
from 共用.册 import 段表

轴根 = os.path.join(工区, ".dsh-switchman", "axis", "正本", "轴")
记根 = os.path.join(工区, "记忆")
页名 = re.compile(r"^(\d{2})\.(\d{2})-(\d{2})\.(\d{2})$")
轴行 = re.compile(r"^-\s+([A-Z]+)\s")
带点 = re.compile(r"\d{2}:\d{2}-\d{2}:\d{2}")

行们 = 段表.表()          # 全部天
按天 = collections.OrderedDict()
for 行 in 行们:
    按天.setdefault(行["天"], []).append(行)

明细 = []
总段 = len(行们)
无轴 = []
轴多余 = []
页少 = []
页多 = []
页怪 = []
轴天们 = sorted(f[:-3] for f in os.listdir(轴根) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.md$", f))
轴行数 = {}
轴带钟 = {}
轴号们 = {}
for 天 in 轴天们:
    路 = os.path.join(轴根, 天 + ".md")
    with io.open(路, encoding="utf-8") as f:
        文 = f.read()
    号们 = []
    n钟 = 0
    for 句 in 文.splitlines():
        m = 轴行.match(句)
        if not m:
            continue
        号们.append(m.group(1))
        if 带点.search(句.split("]", 1)[0]):
            n钟 += 1
    轴行数[天] = len(号们)
    轴带钟[天] = n钟
    轴号们[天] = 号们

for 天, 段们 in 按天.items():
    段号们 = [s["号"] for s in 段们]
    有 = 轴号们.get(天, [])
    缺 = [x for x in 段号们 if x not in 有]
    多 = [x for x in 有 if x not in 段号们]
    重复 = [x for x, c in collections.Counter(有).items() if c > 1]
    if 缺:
        无轴.append((天, 缺))
    if 多:
        轴多余.append((天, 多))
    # 页
    天路 = os.path.join(记根, 天)
    页们 = []
    if os.path.isdir(天路):
        for f in os.listdir(天路):
            全 = os.path.join(天路, f)
            if not os.path.isdir(全):
                continue
            if 页名.match(f):
                页们.append(f)
            else:
                页怪.append((天 + "/" + f))
    页们.sort()
    明细.append("%s 段%d 号%s..%s 页%d 轴行%d 带钟%d 缺%s 多%s 重%s" % (
        天, len(段们), 段号们[0], 段号们[-1], len(页们),
        轴行数.get(天, 0), 轴带钟.get(天, 0),
        ",".join(缺) or "-", ",".join(多) or "-", ",".join(重复) or "-"))
    if len(页们) < len(段们):
        页少.append((天, len(段们), len(页们)))
    elif len(页们) > len(段们):
        页多.append((天, len(段们), len(页们)))

总页 = sum(len([f for f in os.listdir(os.path.join(记根, 天))
              if os.path.isdir(os.path.join(记根, 天, f)) and 页名.match(f)])
          for 天 in 按天 if os.path.isdir(os.path.join(记根, 天)))
总轴行 = sum(轴行数.values())
总带钟 = sum(轴带钟.values())

头 = []
头.append("段表天数 %d，段 %d" % (len(按天), 总段))
头.append("轴文件 %d 份（%s..%s），轴行 %d，其中带手抄时间 %d" % (
    len(轴天们), 轴天们[0] if 轴天们 else "-", 轴天们[-1] if 轴天们 else "-", 总轴行, 总带钟))
头.append("页目录 %d 个" % 总页)
头.append("段在轴里找不到行：%d 天 %s" % (len(无轴), 无轴 if len(无轴) <= 6 else str(无轴[:6]) + "..."))
头.append("轴里有行、段表没这段：%d 天 %s" % (len(轴多余), 轴多余[:6]))
头.append("页数 < 段数：%s" % (页少,))
头.append("页数 > 段数：%s" % (页多,))
头.append("名字不合 页名 的目录 %d 个：%s" % (len(页怪), 页怪[:8]))
缺总和 = sum(len(x[1]) for x in 无轴)
头.append("缺行合计 %d 段" % 缺总和)

文 = "\n".join(头) + "\n---- 按天 ----\n" + "\n".join(明细) + "\n"
io.open(os.path.join(工区, ".dsh-switchman", "run", "_量老天.out.txt"), "w", encoding="utf-8").write(文)
print("\n".join(头))
