# coding: utf-8
"""临时：用册里的 切一天 把 2026-11-12 整天切到 _临时页2，验逐字节。跑完就删。"""
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

from 模块 import 切页  # noqa: E402

落盘 = os.path.join(根, ".dsh-switchman", "tools", "_临时页2")
结果 = 切页.切一天("2026-11-12", 落盘=落盘)
print("几段=%s 切了几页=%s 主轴写=%s 问题=%s"
      % (结果["几段"], 结果["切了几页"], 结果["主轴写"], 结果["问题"]))
