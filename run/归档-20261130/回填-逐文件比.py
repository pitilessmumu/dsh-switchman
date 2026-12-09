# -*- coding: utf-8 -*-
"""历史回填 20261120-1932：跟备份逐文件比，确认只有该动的动了。

记忆\轴 全目录逐文件 sha 对比（备份目录 轴\）；记忆\轴.md 逐行 diff（只列改动行号与前后）。
"""
import difflib
import hashlib
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
备份 = os.path.join(根, ".dsh-switchman", "backups", "历史回填-20261120-1932")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


活根 = os.path.join(根, "记忆", "轴")
备根 = os.path.join(备份, "轴")


def 树(根_):
    出 = {}
    for 目, _, 件们 in os.walk(根_):
        for 名 in 件们:
            路 = os.path.join(目, 名)
            出[os.path.relpath(路, 根_)] = sha(路)
    return 出


活, 备 = 树(活根), 树(备根)
print("== 记忆\\轴 全目录逐文件比 ==")
print("活 %d 份 / 备 %d 份" % (len(活), len(备)))
for k in sorted(set(活) | set(备)):
    a, b = 备.get(k), 活.get(k)
    if a != b:
        print("  变：%s" % k)
print("（上面没列的都一致）")


def 行(路):
    with open(路, encoding="utf-8") as f:
        return f.read().splitlines()


旧行, 新行 = 行(os.path.join(备份, "轴.md")), 行(os.path.join(根, "记忆", "轴.md"))
dif = [d for d in difflib.unified_diff(旧行, 新行, lineterm="", n=0) if d[:1] in "+-" and d[:3] not in ("+++", "---")]
print("== 记忆\\轴.md 改动 %d 行 ==" % len(dif))
for d in dif:
    print(d[:96])
