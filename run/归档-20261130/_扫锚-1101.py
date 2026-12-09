# coding: utf-8
"""刷完之后扫一遍：11-01 这 47 根针的轮号，在现在（真末）的段窗里还对不对。

只读。开跑：设好 PYTHONPATH 后 python .dsh-switchman\run\_扫锚-1101.py
"""
import os
import re

from run.共用.册 import 查看, 抽屉, 生成, 路径

根 = os.fspath(路径.快捷方式树())
柜 = 抽屉.读()
条目 = 生成.拼清单(柜, "2026-11-01", 根=根)[0]
临 = os.path.join(os.fspath(路径.工作()), "旧指针-0716", "_扫锚.md")

坏 = []
好坏 = 0
for e in sorted(条目, key=lambda x: x["段"]):
    段 = e["段"]
    锚 = str(e.get("锚") or e.get("轮") or "").strip()
    try:
        r = 查看.查("2026-11-01", 段, 锚句=锚, md=临)
    except BaseException as exc:  # noqa: BLE001
        坏.append((段, 锚, "抛 %s: %s" % (type(exc).__name__, exc)))
        continue
    说 = r.get("说明") or ""
    if not r.get("成"):
        坏.append((段, 锚, 说 or r.get("错") or "打不开"))
    elif re.search(r"超出这一段|找不到|没带锚", 说):
        坏.append((段, 锚, 说[:70]))
    else:
        好坏 += 1

print("11-01 针 %d 根：锚对得上 %d，对不上 %d" % (len(条目), 好坏, len(坏)))
for 段, 锚, 说 in 坏:
    print("  %-18s 锚 %-4s %s" % (段, 锚, 说))
