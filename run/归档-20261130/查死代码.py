# coding: utf-8
"""查「只被 cmd_sanitize / cmd_land 用到」的死代码：把这两个口挖掉，还剩下哪些没人调。

做法：先建文件内调用图（谁身上点了谁的名字），种子＝所有 def 去掉这两个口，
从种子走一遍；走不到的就是「挖掉那两个口之后没人调」的。
再拿全库（除 旧\\ 和 测试.py）跟延迟注册表核一遍，确认外面也没人点它。
只报告，不删。
"""
import ast
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

文们 = [
    os.path.join(".dsh-switchman", "v3", "run", "模块", "写轴", "轴本体.py"),
    os.path.join(".dsh-switchman", "v3", "run", "模块", "写轴", "__init__.py"),
]
挖掉 = {"cmd_sanitize", "cmd_land"}
根 = os.path.join(".dsh-switchman", "v3")


def 是死的路(路):
    p = 路.replace("/", os.sep)
    return (os.sep + "旧" + os.sep) in p or p.endswith("测试.py")


def 解析(文):
    源 = io.open(文, encoding="utf-8").read()
    树 = ast.parse(源)
    出 = {}

    def 走(结):
        for 子 in ast.iter_child_nodes(结):
            if isinstance(子, ast.FunctionDef):
                出[子.name] = (子, 子.lineno, getattr(子, "end_lineno", 子.lineno))
                走(子)
            elif isinstance(子, ast.ClassDef):
                走(子)

    走(树)
    return 源, 出


表们 = {}
for 文 in 文们:
    表们[文] = 解析(文)

全名 = set()
for 文 in 文们:
    全名 |= set(表们[文][1])

# 边：每个函数体里出现的、属于全名的名字（行内扫，够用；注释行不算）
边 = {名: set() for 名 in 全名}
总根边 = set()
for 文 in 文们:
    源, 表 = 表们[文]
    行们 = 源.splitlines()
    已盖 = set()
    for 名, (结, 起, 止) in 表.items():
        for i in range(起 - 1, 止):
            if i >= len(行们):
                break
            t = 行们[i]
            if re.match(r"\s*(def|class)\s+", t):
                continue
            for m in re.finditer(r"([A-Za-z_\u4e00-\u9fa5][\w\u4e00-\u9fa5]*)\s*\(", t):
                被 = m.group(1)
                if 被 in 全名 and 被 != 名:
                    边[名].add(被)
        for i in range(起 - 1, 止):
            已盖.add(i)
    # 模块级（函数外）的调用也算根
    for i, t in enumerate(行们):
        if i in 已盖 or re.match(r"\s*(def|class)\s+", t):
            continue
        for m in re.finditer(r"([A-Za-z_\u4e00-\u9fa5][\w\u4e00-\u9fa5]*)\s*\(", t):
            if m.group(1) in 全名:
                总根边.add(m.group(1))

# 种子：外面有人调的名字（除 旧\、测试.py）＋ 按名字取（共用.调／记延迟）＋ 模块级直接点的
种子 = set()
for 处, _, 名们 in os.walk(根):
    for f in 名们:
        if not f.endswith(".py"):
            continue
        路 = os.path.join(处, f)
        if os.path.abspath(路) in [os.path.abspath(x) for x in 文们] or 是死的路(路):
            continue
        try:
            行们 = io.open(路, encoding="utf-8", errors="replace").read().splitlines()
        except OSError:
            continue
        for t in 行们:
            for m in re.finditer(r"([A-Za-z_\u4e00-\u9fa5][\w\u4e00-\u9fa5]*)\s*\(", t):
                if m.group(1) in 全名:
                    种子.add(m.group(1))
            for m in re.finditer(r"(?:调|记延迟)\(\s*[\"']([^\"']+)[\"']", t):
                if m.group(1) in 全名:
                    种子.add(m.group(1))          # 按名字取：静态看不见，必须当活的
种子 |= 总根边
种子 -= 挖掉

到 = set(种子)
栈 = list(种子)
while 栈:
    名 = 栈.pop()
    for 被 in 边.get(名, ()):
        if 被 in 挖掉 or 被 in 到:
            continue
        到.add(被)
        栈.append(被)

死 = sorted(全名 - 到 - 挖掉)

# 外面还有没有人点它：全库扫一遍（除 旧\ 与 测试.py），外加延迟注册表里的名字
外面 = {}
for 处, _, 名们 in os.walk(根):
    for f in 名们:
        if not f.endswith(".py"):
            continue
        路 = os.path.join(处, f)
        if os.path.abspath(路) in [os.path.abspath(x) for x in 文们] or 是死的路(路):
            continue
        try:
            行们 = io.open(路, encoding="utf-8", errors="replace").read().splitlines()
        except OSError:
            continue
        for i, t in enumerate(行们, 1):
            for m in re.finditer(r"([A-Za-z_\u4e00-\u9fa5][\w\u4e00-\u9fa5]*)\s*\(", t):
                if m.group(1) in 死:
                    外面.setdefault(m.group(1), []).append("%s:%d" % (路, i))
            for m in re.finditer(r"(?:调|记延迟)\(\s*[\"']([^\"']+)[\"']", t):
                if m.group(1) in 死:
                    外面.setdefault(m.group(1), []).append("%s:%d（按名字取）" % (路, i))

print("挖掉 %s 之后没人调的：%d 个" % ("／".join(sorted(挖掉)), len(死)))
合计 = 0
for 文 in 文们:
    源, 表 = 表们[文]
    我 = [(表[名][1], 表[名][2], 名) for 名 in 死 if 名 in 表]
    if not 我:
        continue
    print("\n== %s" % os.path.basename(文))
    for 起, 止, 名 in sorted(我):
        标 = "  ← 外面还点它：" + "、".join(外面[名][:3]) if 名 in 外面 else ""
        print("   %5d-%-5d %-16s%s" % (起, 止, 名, 标))
        合计 += 止 - 起 + 1
print("\n合计 %d 行（外面还点到的那些别删）" % 合计)

# 测试里谁点了这些名字（删完要一起清）
测 = {}
for f in ("测试.py",):
    路 = os.path.join(".dsh-switchman", "v3", "run", "模块", "写轴", f)
    if not os.path.isfile(路):
        continue
    行们 = io.open(路, encoding="utf-8").read().splitlines()
    for i, t in enumerate(行们, 1):
        for m in re.finditer(r"([A-Za-z_\u4e00-\u9fa5][\w\u4e00-\u9fa5]*)\s*\(", t):
            if m.group(1) in 死 or m.group(1) in 挖掉:
                测.setdefault(m.group(1), []).append(i)
print("\n测试.py 里点到这些名字的行：")
for 名, 行们 in sorted(测.items()):
    print("   %-16s %s" % (名, 行们))
