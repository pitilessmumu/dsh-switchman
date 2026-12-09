# coding: utf-8
"""处置 记忆\\_旧段：能切出来的整目录挪到 E 盘留底，切不出来的原地不动。

判据只有一条：这个段名在**那天轴正本**里还能找到同名的段行——能找到，说明新页已经
覆盖了它，旧目录可退役；找不到，新页盖不住，旧目录是唯一一份，留着。

挪之前再核一遍：新页目录得在、三份 .md 齐。缺一样就不挪，报出来。
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))

from 共用.册 import 轴 as 轴册, 路径 as 路径册            # noqa: E402

mem = str(路径册.记忆())
旧段 = os.path.join(mem, "_旧段")
BK = r"E:\家里备份\backups\C线尾巴-20261113-0507\_旧段退役"
段名_re = re.compile(r"^(\d{2}\.\d{2})-(\d{2}\.\d{2})")

轴段 = {}
for i in range(1, 14):
    天 = "2026-11-%02d" % i
    try:
        轴段[天] = {x["段"] for x in 轴册.读轴(天)["段"]}
    except FileNotFoundError:
        轴段[天] = set()

退 = 留 = 0
表 = []
for 天 in sorted(os.listdir(旧段)):
    天路 = os.path.join(旧段, 天)
    if not os.path.isdir(天路):
        continue
    for 段 in sorted(os.listdir(天路)):
        段路 = os.path.join(天路, 段)
        if not os.path.isdir(段路):
            continue
        m = 段名_re.match(段)
        名 = "%s-%s" % (m.group(1), m.group(2)) if m else ""
        能 = bool(名) and 名 in 轴段.get(天, set())
        if not 能:
            留 += 1
            表.append((天, 段, "切不出", "留原处"))
            continue
        新页 = os.path.join(mem, 天, 段)
        if not os.path.isdir(新页):
            # 撞名才补 -<sid8> 后缀；没撞名的那天新页就是裸段名（切页 的 _起名 那条口径）
            新页 = os.path.join(mem, 天, 名)
        缺 = []
        if not os.path.isdir(新页):
            缺.append("新页目录不在")
        else:
            for 类 in ("对话", "思考", "接力"):
                if not os.path.isfile(os.path.join(新页, "%s-%s.md" % (os.path.basename(新页), 类))):
                    缺.append("缺 %s 页" % 类)
        if 缺:
            留 += 1
            表.append((天, 段, "切得出", "没挪（%s）" % "；".join(缺)))
            print("!! %s %s 不敢挪：%s" % (天, 段, "；".join(缺)))
            continue
        到 = os.path.join(BK, 天, 段)
        if os.path.exists(到):
            raise SystemExit("目标已经在，不覆盖：%s" % 到)
        os.makedirs(os.path.dirname(到), exist_ok=True)
        shutil.move(段路, 到)
        退 += 1
        表.append((天, 段, "切得出", "已退役 → E 盘"))
        print("退役 %s / %s" % (天, 段))

print("")
print("段名｜能不能切｜处置")
for 天, 段, 能, 处置 in 表:
    print("%s / %s｜%s｜%s" % (天, 段, 能, 处置))
print("")
print("退役 %d 个、留原处 %d 个、_旧段 剩 %d 个顶层天"
      % (退, 留, len([d for d in os.listdir(旧段) if os.path.isdir(os.path.join(旧段, d))])))
