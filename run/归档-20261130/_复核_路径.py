# -*- coding: utf-8 -*-
"""复审用：看两份 config 各自算出什么路径（只读，不建目录）。"""
import importlib.util
import os
import sys

候选 = {
    "v3": r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3",
    "备份": r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\backups\WB-手术前留底-20261112-1041\②V3工地手术前",
}

for 名, d in 候选.items():
    p = os.path.join(d, "config.py")
    spec = importlib.util.spec_from_file_location("cfg_%s" % ("v3" if 名 == "v3" else "bak"), p)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
        print(名, "HERE=", m.HERE)
        print("   ROOT=", m.ROOT, "| 工地根=", m.工地根)
        print("   DB=", m.DB, "| 存在", os.path.isfile(m.DB))
        print("   MODELS=", m.MODELS, "| 存在", os.path.isdir(m.MODELS))
        print("   CORPUS=", m.CORPUS, "| 存在", os.path.isdir(m.CORPUS))
        print("   LAB=", m.LAB)
    except Exception as e:
        print(名, "加载失败:", type(e).__name__, e)
    sys.modules.pop("cfg_v3", None)
    sys.modules.pop("cfg_bak", None)
