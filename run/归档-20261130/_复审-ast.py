# -*- coding: utf-8 -*-
"""复审用：册目录 AST 契约扫描。只读。"""
import ast
import os
import sys

册 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run\共用\册"
本地根 = {"config", "axis", "route", "hybrid", "db", "pages", "key", "recall", "reject",
        "relay", "quiz", "find", "inject", "抽片", "抽屉", "弯管", "投递", "生成器", "查看器",
        "留痕", "自查", "鸣铃", "收工", "空壳册", "supersede", "vec", "rerank", "axis_lane"}
问题 = []
for fn in sorted(os.listdir(册)):
    if not fn.endswith(".py"):
        continue
    p = os.path.join(册, fn)
    src = open(p, encoding="utf-8").read()
    try:
        t = ast.parse(src)
    except SyntaxError as e:
        问题.append("%s 语法错 %s" % (fn, e))
        continue
    顶层重活 = []
    for node in t.body:
        # 顶层调用：读文件/连库/子进程/exit
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            f = node.value.func
            name = getattr(f, "attr", None) or getattr(f, "id", None)
            if name in {"connect", "open", "run", "Popen", "system", "exit", "print", "makedirs"}:
                顶层重活.append("L%d %s()" % (node.lineno, name))
        if isinstance(node, (ast.If, ast.Try, ast.For, ast.While, ast.With)):
            顶层重活.append("L%d %s 顶层控制流" % (node.lineno, type(node).__name__))
    imports = []
    for node in ast.walk(t):
        if isinstance(node, ast.Import):
            imports += [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            imports.append(("." * (node.level or 0)) + (node.module or ""))
    错 = []
    for m in imports:
        if m == "config" or m.startswith("config."):
            错.append("import config")
        elif m.startswith("."):
            continue        # 包内相对导入：允许
        elif m.startswith("run."):
            continue        # 工地内包路径：允许
        else:
            base = m.split(".")[0]
            if base in 本地根:
                错.append("根上本地件 import " + m)
    # print / sys.exit / subprocess
    罪名 = list(错)
    for node in ast.walk(t):
        if isinstance(node, ast.Call):
            f = node.func
            nm = getattr(f, "attr", None) or getattr(f, "id", None)
            if nm == "print":
                罪名.append("print L%d" % node.lineno)
            if nm == "exit":
                罪名.append("sys.exit L%d" % node.lineno)
            if nm in {"Popen", "run", "call", "check_output", "system"}:
                src_seg = ast.get_source_segment(src, node) or ""
                if "subprocess" in src_seg or "os.system" in src_seg:
                    罪名.append("子进程 L%d" % node.lineno)
        if isinstance(node, ast.If):
            seg = ast.get_source_segment(src, node.test) or ""
            if "__main__" in seg:
                罪名.append("有 __main__ 块 L%d" % node.lineno)
    if 罪名 or 顶层重活:
        print("%-14s %s" % (fn, "；".join(罪名 + 顶层重活)))
        for x in 罪名:
            if "print" in x or "子进程" in x or "exit" in x:
                问题.append((fn, x))
print("---- 只列有问题的行；无输出=全部干净 ----")
print("汇总：文件数 %d，print/exit/子进程 命中 %d" % (len([f for f in os.listdir(册) if f.endswith('.py')]), len(问题)))
