# -*- coding: utf-8 -*-
"""视图（记忆\轴\<天>.md）里那条欠账还印着 [ ]——正本 01:07:45 已改成 [x]，
视图是 01:07:29 刷的，早了 16 秒。这里只把视图对齐正本，再让 切页 重生成主轴。"""
import os, shutil, datetime

ROOT = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
P = os.path.join(ROOT, r"记忆\轴\2026-11-13.md")
BAK = r"E:\家里备份\backups"
ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
os.makedirs(BAK, exist_ok=True)
shutil.copy2(P, os.path.join(BAK, "2026-11-13-轴视图-改前-%s.md" % ts))

s = open(P, encoding="utf-8").read()
old = "- [ ] 2026-11-13 00:28:15-01:03:49"
n = s.count(old)
s = s.replace(old, "- [x] 2026-11-13 00:28:15-01:03:49")
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("视图改了", n, "处；备份到", os.path.join(BAK, "2026-11-13-轴视图-改前-%s.md" % ts))

主 = os.path.join(ROOT, r"记忆\2026-11-13\2026-11-13-时间主轴.md")
if os.path.exists(主):
    shutil.copy2(主, os.path.join(BAK, "2026-11-13-时间主轴-删前-%s.md" % ts))
    os.remove(主)
    print("旧主轴删了（备份留底）")
