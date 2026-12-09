# coding: utf-8
"""把新切的页搬进真记忆：新段目录覆盖、只在真的旧段目录挪进 记忆\\_旧段\\<天>\\、主轴覆盖。
逐天做，做完一天跑一次 main.py 核页 <天>，记录结论。
用法：python _重切-搬.py --看            （只看要做什么，不动）
      python _重切-搬.py --干            （真搬 11-01..11-12，11-13 只比对不搬）
"""
import io
import json
import os
import shutil
import subprocess
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
工地 = os.path.join(根, ".dsh-switchman", "v3")
新根 = os.path.join(根, ".dsh-switchman", "tools", "_重切页")
真根 = os.path.join(根, "记忆")
旧段根 = os.path.join(真根, "_旧段")
py = os.path.join(根, ".dsh-switchman", "voice", ".venv", "Scripts", "python.exe")
天们 = ["2026-11-%02d" % i for i in range(1, 13)]
干 = "--干" in sys.argv

结果 = {}
总挪 = 0
for 天 in 天们:
    新 = os.path.join(新根, 天)
    真 = os.path.join(真根, 天)
    新段 = sorted(x for x in os.listdir(新) if os.path.isdir(os.path.join(新, x)))
    真段 = sorted(x for x in os.listdir(真) if os.path.isdir(os.path.join(真, x)))
    覆盖, 缺 = [], []
    for 段 in 新段:
        目录 = os.path.join(新, 段)
        件们 = [f for f in os.listdir(目录) if os.path.isfile(os.path.join(目录, f))]
        if len(件们) != 3:
            raise SystemExit("%s %s 新页不是三份：%s" % (天, 段, 件们))
        for f in 件们:
            if os.path.getsize(os.path.join(目录, f)) == 0:
                raise SystemExit("%s %s\\%s 是 0 字节，停" % (天, 段, f))
        覆盖.append(段)
    旧段 = [x for x in 真段 if x not in set(新段)]
    主轴新 = os.path.join(新, 天 + "-时间主轴.md")
    if not os.path.isfile(主轴新):
        raise SystemExit("%s 新主轴不在" % 天)
    print("%s 覆盖段=%d 旧段=%d 主轴=有" % (天, len(覆盖), len(旧段)))
    if 旧段:
        print("   挪走的旧段：" + "、".join(旧段))
    结果[天] = {"覆盖": 覆盖, "旧段": 旧段}
    if not 干:
        continue
    for 段 in 覆盖:
        源 = os.path.join(新, 段)
        标 = os.path.join(真, 段)
        os.makedirs(标, exist_ok=True)
        for f in os.listdir(源):
            shutil.copy2(os.path.join(源, f), os.path.join(标, f))
    for 段 in 旧段:
        源 = os.path.join(真, 段)
        标 = os.path.join(旧段根, 天, 段)
        if os.path.exists(标):
            raise SystemExit("旧段目标已存在：%s" % 标)
        os.makedirs(os.path.dirname(标), exist_ok=True)
        shutil.move(源, 标)
        总挪 += 1
    shutil.copy2(主轴新, os.path.join(真, 天 + "-时间主轴.md"))
    核 = subprocess.run([py, os.path.join(工地, "run", "main", "main.py"), "核页", 天],
                        cwd=工地, capture_output=True, text=True, encoding="utf-8")
    尾部 = [x for x in (核.stdout or "").splitlines() if x.strip()]
    结果[天]["核页 rc"] = 核.returncode
    结果[天]["核页尾"] = 尾部[-3:]
    print("   核页 rc=%s  %s" % (核.returncode, " / ".join(尾部[-2:])))

print("干=%s 挪走旧段合计=%d" % (干, 总挪))
with open(os.path.join(新根, "_比对", "_搬运结果.json"), "w", encoding="utf-8") as fh:
    json.dump(结果, fh, ensure_ascii=False, indent=1)
