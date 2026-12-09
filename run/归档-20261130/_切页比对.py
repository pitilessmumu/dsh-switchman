# coding: utf-8
"""一次性验收脚本：同一套内核（册\页）与旧模块（备份那份）各切一天，逐字节比；
再把新切出来的跟真页目录 记忆\2026-11-12 比。只读日志、只写临时目录，不碰真页。

跑之前先把旧模块摆回来（验完可以删，别留在树上）：
    Copy-Item 'E:\家里备份\backups\切段下沉-20261113-034742\切页__init__.py.bak' `
              '.dsh-switchman\tools\_旧切页\__init__.py'

跑法：python .dsh-switchman\tools\_切页比对.py
"""
import hashlib
import importlib
import os
import shutil
import sys

场地 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman"
工地run = os.path.join(场地, "v3", "run")
工具 = os.path.join(场地, "tools")
新根 = os.path.join(工具, "_临时页")
旧根 = os.path.join(工具, "_旧页")
真根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\记忆\2026-11-12"
工具根 = 工具

sys.path.insert(0, 工地run)
import 共用  # noqa: E402


def 树(根):
    表 = {}
    for 底, _子, 件们 in os.walk(根):
        for 件 in 件们:
            路 = os.path.join(底, 件)
            with open(路, "rb") as fh:
                表[os.path.relpath(路, 根).replace("\\", "/")] = hashlib.sha256(fh.read()).hexdigest()
    return 表


def 比(表a, 表b):
    同名不同 = [k for k in 表a if k in 表b and 表a[k] != 表b[k]]
    只在a = sorted(k for k in 表a if k not in 表b)
    只在b = sorted(k for k in 表b if k not in 表a)
    return 同名不同, 只在a, 只在b


for d in (新根, 旧根):
    if os.path.isdir(d):
        shutil.rmtree(d)

得 = 共用.调("切一天", "2026-11-12", 落盘=新根)
print("新内核：段 %d，页 %d，问题 %d 条，主轴 %s" % (得["几段"], 得["切了几页"], len(得["问题"]), 得["主轴写"]))
if 得["问题"]:
    for x in 得["问题"]:
        print("  问题：" + x)

sys.path.insert(0, 工具根)
旧模块 = importlib.import_module("_旧切页")
得旧 = 旧模块.切一天("2026-11-12", 落盘=旧根)
print("旧模块：段 %d，页 %d，问题 %d 条，主轴 %s" % (得旧["几段"], 得旧["切了几页"], len(得旧["问题"]), 得旧["主轴写"]))
if 得旧["问题"]:
    for x in 得旧["问题"]:
        print("  旧问题：" + x)

print("返回字段一致：", sorted(得) == sorted(得旧), "｜段清单一致：",
      [(s["段"], s["页数"], s["字"]) for s in 得["段"]] == [(s["段"], s["页数"], s["字"]) for s in 得旧["段"]])

a, b = 树(新根), 树(旧根)
不同, 只新, 只旧 = 比(a, b)
print("新 vs 旧：文件 %d / %d，哈希不同 %d，只在新 %d，只在旧 %d"
      % (len(a), len(b), len(不同), len(只新), len(只旧)))
for k in 不同[:20]:
    print("  不同：" + k)
for k in 只新[:10]:
    print("  只在新：" + k)
for k in 只旧[:10]:
    print("  只在旧：" + k)

c = 树(真根)
a2 = 树(os.path.join(新根, "2026-11-12"))
不同2, 只新2, 只真2 = 比(a2, c)
print("新 vs 真页：文件 %d / %d，哈希不同 %d，只在新 %d，只在真 %d"
      % (len(a2), len(c), len(不同2), len(只新2), len(只真2)))
for k in 不同2:
    print("  不同：" + k)
for k in 只新2:
    print("  只在新：" + k)
for k in 只真2:
    print("  只在真：" + k)
