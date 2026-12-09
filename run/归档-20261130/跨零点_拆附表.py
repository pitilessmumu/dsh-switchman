# coding: utf-8
"""拆旧页：附表占多少字？把「附：非木木来源」挖掉以后，旧页跟新页差多少？
再把两边木木那几句的头一句逐个列出来对（短，便于肉眼核）。
"""
import io
import os
import re

工具 = os.path.dirname(os.path.abspath(__file__))
工作区 = os.path.abspath(os.path.join(工具, "..", ".."))
旧根 = os.path.join(工作区, "记忆", "_旧段")
新根 = os.path.join(工具, "_跨零点")
三 = [("2026-11-05", "23.50-00.31"), ("2026-11-06", "23.20-00.15"), ("2026-11-07", "23.53-00.13")]


def 读(路):
    return io.open(路, encoding="utf-8").read() if os.path.isfile(路) else ""


def 木木句(文):
    出 = []
    for m in re.finditer(r"\*\*\[(?:打|说)\] 木木 \[(\d{2}:\d{2}:\d{2})\]\*\*\s*\n+\s*(.{0,28})", 文):
        出.append((m.group(1), re.sub(r"\s+", " ", m.group(2))))
    return 出


for 天, 段 in 三:
    旧 = 读(os.path.join(旧根, 天, 段, "%s-对话.md" % 段))
    新 = 读(os.path.join(新根, 天, 段, "%s-对话.md" % 段))
    k = 旧.find("附：非木木来源")
    附表 = 旧[k:] if k >= 0 else ""
    去附 = 旧[:k] if k >= 0 else 旧
    print("=" * 78)
    print("%s %s" % (天, 段))
    print("  旧全 %d 字；附表 %d 字（占 %.0f%%）；去掉附表 %d 字；新 %d 字（比 %.3f）"
          % (len(旧), len(附表), 100.0 * len(附表) / max(len(旧), 1), len(去附), len(新),
             len(新) / max(len(去附), 1)))
    a, b = 木木句(旧), 木木句(新)
    if a != b:
        sa, sb = set(a), set(b)
        print("  木木句只在旧：%s" % (sorted(sa - sb),))
        print("  木木句只在新：%s" % (sorted(sb - sa),))
    else:
        print("  木木句 %d 条，逐条一致（时间 + 头 28 字）" % len(a))
