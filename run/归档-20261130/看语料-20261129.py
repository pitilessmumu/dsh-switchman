# -*- coding: utf-8 -*-
"""语料现在长什么样：模块对外口、语料目录在哪、一共几份、最新到哪天。"""
import datetime
import glob
import importlib
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
for p in (r".dsh-switchman\v3", r".dsh-switchman\v3\run"):
    if p not in sys.path:
        sys.path.insert(0, p)
语 = importlib.import_module("共用.册.语料")
print("对外名：", [n for n in dir(语) if not n.startswith("_")][:40])
for 名 in ("路", "目录", "语料根", "根"):
    值 = getattr(语, 名, None)
    if 值 is not None:
        try:
            print("  %s() -> %r" % (名, 值() if callable(值) else 值))
        except Exception as e:
            print("  %s() 炸 %s" % (名, e))

候选 = [r".dsh-switchman\corpus", r"sandbox-v3\corpus", r"记忆\语料", r".dsh-switchman\语料", r"sandbox-v3\语料"]
for d in 候选:
    if os.path.isdir(d):
        文件 = [p for p in glob.glob(os.path.join(d, "**", "*"), recursive=True) if os.path.isfile(p)]
        文件.sort(key=lambda p: os.path.getmtime(p))
        最近 = 文件[-1] if 文件 else ""
        print("目录 %s：%d 个文件%s" % (d, len(文件),
              "，最新 %s（%s）" % (os.path.basename(最近),
                                 datetime.datetime.fromtimestamp(os.path.getmtime(最近)).strftime("%m-%d %H:%M")) if 最近 else ""))
