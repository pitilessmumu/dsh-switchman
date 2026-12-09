# -*- coding: utf-8 -*-
"""数几个硬数字，只打印计数，不改任何东西。

用法（cwd 必须是 .dsh-switchman\\v3）：
  voice\\.venv\\Scripts\\python.exe ..\\tools\\数数-20261113.py
"""
import sys
from pathlib import Path

V3 = Path(__file__).resolve().parents[1] / "v3"
sys.path.insert(0, str(V3 / "run"))

import 共用                                          # noqa: E402
from main import main as _m                          # noqa: E402

册 = sorted((V3 / "run" / "共用" / "册").glob("*.py"))
表 = 共用.清单()
print("册目录 py 件数 =", len(册))
print("能调 =", len(表["能调"]), "| 还没搬 =", len(表["还没搬"]), list(表["还没搬"]))
print("旧名 =", len(表["旧名"]))
print("模块 =", len(_m._模块表), list(_m._模块表))
print("子命令 =", len(_m.子命令))
print("册文件行数合计 =", sum(len(p.read_text(encoding="utf-8").splitlines()) for p in 册))
