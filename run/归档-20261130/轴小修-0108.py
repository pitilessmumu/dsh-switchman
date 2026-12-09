# -*- coding: utf-8 -*-
"""轴上两处小修：①B 行的用量串写坏了（~~176k tokens tokens）；②这条欠账已补，改成 [x]。"""
import os, shutil, datetime

P = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\axis\正本\轴\2026-11-13.md"
BAK = r"E:\家里备份\backups"
os.makedirs(BAK, exist_ok=True)
ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
shutil.copy2(P, os.path.join(BAK, "2026-11-13-轴-改前-%s.md" % ts))

s = open(P, encoding="utf-8").read()
n1 = s.count("~~176k tokens tokens")
s = s.replace("~~176k tokens tokens", "~176k tokens")
n2 = s.count("- [ ] 2026-11-13 00:28:15-01:03:49")
s = s.replace("- [ ] 2026-11-13 00:28:15-01:03:49", "- [x] 2026-11-13 00:28:15-01:03:49")
open(P, "w", encoding="utf-8", newline="\n").write(s)
print("用量串改了", n1, "处；欠账行改了", n2, "处；备份", os.path.join(BAK, "2026-11-13-轴-改前-%s.md" % ts))
