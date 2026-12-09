# coding: utf-8
"""搬完的收尾核对：12 天真页段目录集合 == 新切段目录集合；旧段总目录数；主轴逐字节一致。"""
import hashlib
import io
import os

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
真根 = os.path.join(根, "记忆")
新根 = os.path.join(根, ".dsh-switchman", "tools", "_重切页")


def h(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


总旧 = 0
坏 = []
for i in range(1, 13):
    天 = "2026-11-%02d" % i
    真, 新 = os.path.join(真根, 天), os.path.join(新根, 天)
    a = set(x for x in os.listdir(真) if os.path.isdir(os.path.join(真, x)))
    b = set(x for x in os.listdir(新) if os.path.isdir(os.path.join(新, x)))
    if a != b:
        坏.append("%s 段集合不一致：真多 %s 新多 %s" % (天, sorted(a - b), sorted(b - a)))
    if h(os.path.join(真, 天 + "-时间主轴.md")) != h(os.path.join(新, 天 + "-时间主轴.md")):
        坏.append("%s 主轴不一致" % 天)
    旧 = os.path.join(真根, "_旧段", 天)
    if os.path.isdir(旧):
        总旧 += len([x for x in os.listdir(旧) if os.path.isdir(os.path.join(旧, x))])
print("12 天段集合/主轴：%s" % ("全一致" if not 坏 else "；".join(坏)))
print("_旧段 里挪进来的目录合计：%d" % 总旧)
