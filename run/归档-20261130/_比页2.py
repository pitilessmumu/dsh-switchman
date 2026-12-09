# coding: utf-8
"""临时：_临时页 与 _临时页2 逐文件比 sha256。跑完就删。"""
import hashlib
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
旧 = os.path.join(根, ".dsh-switchman", "tools", "_临时页")
新 = os.path.join(根, ".dsh-switchman", "tools", "_临时页2")


def 表(底):
    out = {}
    for d, _dirs, fs in os.walk(底):
        for f in fs:
            p = os.path.join(d, f)
            with open(p, "rb") as fh:
                out[os.path.relpath(p, 底)] = hashlib.sha256(fh.read()).hexdigest()
    return out


a, b = 表(旧), 表(新)
不同 = sorted(k for k in a if k in b and a[k] != b[k])
只在新 = sorted(set(b) - set(a))
只在旧 = sorted(set(a) - set(b))
print("旧 %d 新 %d 不同 %d 只在新 %d 只在旧 %d" % (len(a), len(b), len(不同), len(只在新), len(只在旧)))
for k in 不同[:5]:
    print("不同:", k)
for k in 只在新[:5]:
    print("只在新:", k)
for k in 只在旧[:5]:
    print("只在旧:", k)
