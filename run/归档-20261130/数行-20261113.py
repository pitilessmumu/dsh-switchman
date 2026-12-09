# -*- coding: utf-8 -*-
"""核行数：python splitlines 与字节数，落一份对照表。"""
import hashlib
from pathlib import Path

WS = Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
V3 = WS / ".dsh-switchman" / "v3"
件 = ["run\\共用\\册\\页.py", "run\\共用\\册\\轴.py", "run\\共用\\册\\弯.py",
      "run\\共用\\册\\咀嚼.py", "run\\共用\\册\\进门.py", "run\\共用\\册\\路径.py",
      "run\\共用\\册\\重建索引.py", "run\\模块\\切页\\__init__.py",
      "run\\模块\\写轴\\__init__.py", "run\\模块\\写轴\\轴本体.py",
      "run\\模块\\写轴\\测试.py", "run\\main\\main.py", "run\\共用\\__init__.py",
      "run\\共用\\注册.py"]
行 = ["| 文件 | 行数(splitlines) | 字节 | sha256 前 12 |", "| --- | --- | --- | --- |"]
for f in 件:
    p = V3 / f
    b = p.read_bytes()
    行.append("| `%s` | %d | %d | `%s` |" % (f.replace("\\", "/"), len(b.decode("utf-8").splitlines()),
                                        len(b), hashlib.sha256(b).hexdigest()[:12]))
out = WS / ".dsh-switchman" / "work" / "智谱-手术段-20261113" / "证据-行数-20261113.md"
out.write_text("# 行数实测（2026-11-13 09:1x，python splitlines）\n\n" + "\n".join(行) + "\n",
               encoding="utf-8")
print("\n".join(行))
