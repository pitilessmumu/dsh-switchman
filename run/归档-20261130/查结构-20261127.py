# -*- coding: utf-8 -*-
"""结构体检（机械部分）：AST 扫 模块／册／主程序，把四条规矩变成可数的证据。

只产原料不下判词：谁多少公开口、谁 import 了谁、谁在写哪些文件、行数多少。
判词（哪些破「主程序＋模块」）由二夏照原料自己下。
输出：work\\结构体检-原料-20261127.md（只写这一个文件）；stdout 只打摘要。
"""
import ast
import io
import os

根 = ".dsh-switchman"
模根 = os.path.join(根, "v3", "run", "模块")
册根 = os.path.join(根, "v3", "run", "共用", "册")
主 = os.path.join(根, "v3", "run", "main", "main.py")


def 读(路):
    return io.open(路, encoding="utf-8-sig").read()


def 扫(路径):
    源 = 读(路径)
    树 = ast.parse(源)
    行数 = 源.count("\n") + 1
    公开, 直调模块, 直调册, 写点 = [], [], [], []
    for 节 in ast.walk(树):
        if isinstance(节, (ast.FunctionDef, ast.AsyncFunctionDef)) and not 节.name.startswith("_"):
            公开.append((节.name, 节.lineno))
        if isinstance(节, (ast.Import, ast.ImportFrom)):
            名们 = []
            if isinstance(节, ast.Import):
                名们 = [a.name for a in 节.names]
            else:
                名们 = [节.module or ""] + [a.name for a in 节.names]
            for 名 in 名们:
                if 名.startswith("模块"):
                    直调模块.append((名, 节.lineno))
                if 名.startswith("共用.册.") or 名 == "共用.册":
                    直调册.append((名, 节.lineno))
        if isinstance(节, ast.Call):
            函 = 节.func
            # open(..., "w"/"a"/"x"...) 或 mode= 关键字
            if isinstance(函, ast.Name) and 函.id == "open":
                模式 = ""
                if len(节.args) >= 3 and isinstance(节.args[2], ast.Constant):
                    模式 = str(节.args[2].value)
                for kw in 节.keywords:
                    if kw.arg == "mode" and isinstance(kw.value, ast.Constant):
                        模式 = str(kw.value.value)
                if 模式 and any(c in 模式 for c in ("w", "a", "x", "+")):
                    写点.append((节.lineno, "open(%s)" % 模式))
            # path.write_text / write_bytes / os.remove / shutil.rmtree 也算写面
            if isinstance(函, ast.Attribute) and 函.attr in ("write_text", "write_bytes", "unlink", "mkdir"):
                写点.append((节.lineno, 函.attr))
            if isinstance(函, ast.Attribute) and 函.attr in ("remove", "rmtree") and isinstance(函.value, ast.Name) and 函.value.id in ("os", "shutil"):
                写点.append((节.lineno, "%s.%s" % (函.value.id, 函.attr)))
    return {"行数": 行数, "公开": 公开, "直调模块": 直调模块, "直调册": 直调册, "写点": 写点}


出 = io.open(".dsh-switchman/work/结构体检-原料-20261127.md", "w", encoding="utf-8", newline="\n")
出.write("# 结构体检 · 原料（2026-11-27，AST 机械扫描，判词另下）\n\n")
出.write("规矩四条：主程序唯一入口／包装盒一个口／模块间不直接调（走 共用.调）／册不反调模块。\n\n")

出.write("## 一、模块（v3\\run\\模块\\<名>\\__init__.py）\n\n")
出.write("| 模块 | 行数 | 公开口 | 直调别的模块 | 写盘点 |\n|---|---|---|---|---|\n")
总 = {}
for d in sorted(os.listdir(模根)):
    p = os.path.join(模根, d, "__init__.py")
    if not os.path.isfile(p):
        continue
    r = 扫(p)
    总[d] = r
    直 = "；".join("%s@%d" % t for t in r["直调模块"]) or "—"
    写 = "；".join("L%d %s" % t for t in r["写点"][:8]) + ("…共 %d" % len(r["写点"]) if len(r["写点"]) > 8 else "") or "—"
    出.write("| %s | %d | %d | %s | %s |\n" % (d, r["行数"], len(r["公开"]), 直, 写))

出.write("\n## 二、底册（v3\\run\\共用\\册\\<名>.py）——重点看「直调模块」列（册反调模块=层漏）\n\n")
出.write("| 册 | 行数 | 公开 | 直调模块（反调=层漏） | 写盘点 |\n|---|---|---|---|---|\n")
册总 = {}
for f in sorted(os.listdir(册根)):
    if not f.endswith(".py"):
        continue
    p = os.path.join(册根, f)
    r = 扫(p)
    册总[f[:-3]] = r
    直 = "；".join("%s@%d" % t for t in r["直调模块"]) or "—"
    写 = "；".join("L%d %s" % t for t in r["写点"][:8]) + ("…共 %d" % len(r["写点"]) if len(r["写点"]) > 8 else "") or "—"
    出.write("| %s | %d | %d | %s | %s |\n" % (f[:-3], r["行数"], len(r["公开"]), 直, 写))

出.write("\n## 三、主程序 main.py\n\n")
主r = 扫(主)
出.write("- 行数 %d；模块直调（主程序直调=合规，但列出来备查）：%s\n" % (
    主r["行数"],
    "；".join("%s@%d" % t for t in 主r["直调模块"]) or "—"))
出.write("- 主程序写盘点：%s\n" % ("；".join("L%d %s" % t for t in 主r["写点"][:10]) + ("…共 %d" % len(主r["写点"]) if len(主r["写点"]) > 10 else "") or "—"))

出.write("\n## 四、散件盘点（没进册的 .py，只计数）\n\n")
散 = 0
for 基 in (os.path.join(根, "run"), os.path.join(根, "tools"), os.path.join(根, "watchdog")):
    if os.path.isdir(基):
        n = len([f for f in os.listdir(基) if f.endswith(".py")])
        散 += n
        出.write("- %s：%d 个\n" % (基.replace("/", "\\"), n))
出.write("- 合计 %d 个散件（归拢是已知欠账，不重扫）\n" % 散)

出.close()

# stdout 摘要
宽 = sorted(总.items(), key=lambda kv: -len(kv[1]["公开"]))[:6]
print("公开口最多的模块：", "、".join("%s(%d)" % (k, len(v["公开"])) for k, v in 宽))
反 = [(k, v["直调模块"]) for k, v in 册总.items() if v["直调模块"]]
print("册反调模块：", "；".join("%s→%s" % (k, ",".join(n for n, _ in v)) for k, v in 反) or "无")
互 = [(k, v["直调模块"]) for k, v in 总.items() if v["直调模块"]]
print("模块直调模块：", "；".join("%s→%s" % (k, ",".join(n for n, _ in v)) for k, v in 互) or "无")
散n = sum(len([f for f in os.listdir(b) if f.endswith(".py")]) for b in (os.path.join(根, "run"), os.path.join(根, "tools"), os.path.join(根, "watchdog")) if os.path.isdir(b))
print("散件合计：", 散n)
