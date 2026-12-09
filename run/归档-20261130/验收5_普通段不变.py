# coding: utf-8
"""验收 5：把 2026-11-12 整天切到 _临时页3，再跟 _临时页2（上一版内核切的 49 份）逐文件比 sha256。"""
import hashlib
import io
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "v3", "run")))

import 共用

工具 = os.path.dirname(os.path.abspath(__file__))
旧 = os.path.join(工具, "_临时页2")
新 = os.path.join(工具, "_临时页3")

果 = 共用.调("切一天", "2026-11-12", 落盘=新)
print("切一天：几段=%s 切了几页=%s 主轴写=%s 问题=%s"
      % (果["几段"], 果["切了几页"], 果["主轴写"], 果["问题"]))


def 表(根):
    出 = {}
    for 底, _目录, 文件们 in os.walk(根):
        for 名 in 文件们:
            路 = os.path.join(底, 名)
            出[os.path.relpath(路, 根)] = hashlib.sha256(菜:=open(路, "rb").read()).hexdigest()
    return 出


a, b = 表(旧), 表(新)
只旧 = sorted(set(a) - set(b))
只新 = sorted(set(b) - set(a))
都不同 = sorted(k for k in set(a) & set(b) if a[k] != b[k])
print("旧 %d 份 / 新 %d 份" % (len(a), len(b)))
print("只在旧：%s" % (只旧,))
print("只在新：%s" % (只新,))
print("内容不同：%d 份 %s" % (len(都不同), 都不同[:10]))
print("判定：%s" % ("0 差异" if not (只旧 or 只新 or 都不同) else "有差异"))
