# -*- coding: utf-8 -*-
"""历史回填 20261120-1932：备份 记忆\轴 与 记忆\轴.md，并前后各算一次 sha256。

只做这一件事，输出一份 json 落到备份目录里，供后面核对。
"""
import hashlib
import json
import os
import shutil
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
备份 = os.path.join(根, ".dsh-switchman", "backups", "历史回填-20261120-1932")
要算 = [os.path.join(根, "记忆", "轴", "2026-11-19.md"),
        os.path.join(根, "记忆", "轴", "2026-11-20.md"),
        os.path.join(根, "记忆", "轴.md")]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def 三份():
    return {os.path.relpath(p, 根): sha(p) for p in 要算}


前 = 三份()

if os.path.isdir(备份):
    print("备份目录已存在，不覆盖：%s" % 备份)
    sys.exit(2)
os.makedirs(备份)
shutil.copytree(os.path.join(根, "记忆", "轴"), os.path.join(备份, "轴"))
shutil.copy2(os.path.join(根, "记忆", "轴.md"), os.path.join(备份, "轴.md"))

后 = 三份()

备件 = {
    os.path.join("记忆", "轴", "2026-11-19.md"): sha(os.path.join(备份, "轴", "2026-11-19.md")),
    os.path.join("记忆", "轴", "2026-11-20.md"): sha(os.path.join(备份, "轴", "2026-11-20.md")),
    os.path.join("记忆", "轴.md"): sha(os.path.join(备份, "轴.md")),
}

果 = {"备份目录": 备份, "备份前": 前, "备份后": 后, "备份件": 备件,
      "前后一致": 前 == 后, "备份件一致": 前 == 备件}

with open(os.path.join(备份, "哈希.json"), "w", encoding="utf-8") as f:
    json.dump(果, f, ensure_ascii=False, indent=2)
print(json.dumps(果, ensure_ascii=False, indent=2))
