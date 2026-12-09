# -*- coding: utf-8 -*-
"""外审补件（2026-11-29）：补回四张表里外审说「拿不到东西没法判」的两处。

表三为什么要重做：上一份附件的「首行」列全空——旧脚本里 `首行注释()` 写了却一次没调用；
文件名还以 Python 元组字面量出现（把 `散件们()` 的返回值原样抄进文档）。这份直接出 md，
不再手抄。

表二补证：外审说「零调用就该收成私件」。但注册口是字符串调用（`注册.记("名", …)`、
`共用.调("名")`），扫 `模块.名` 扫不到。这里把他点到名的那些零调用函数逐个查字符串注册，
标出「静态表误报」。

表四补料：外审只看得到 `组块()`，五个助手函数体没给，算不出「指路」和「搬运」各占多少字。
这里用 AST 抽出 `组块()` 与被点名的五个助手，附字数；再从事件流里捞一次真实的注入块原文。

用法：
    python .dsh-switchman\\run\\外审补件-20261129.py [--出 <md 路径>]
默认写到 inbox\\夏沫\\二夏-外审补件-四张表-20261129.md
"""
import ast
import datetime
import glob
import io
import json
import os
import re
import sys

_这里 = os.path.abspath(__file__)
_SW = os.path.dirname(os.path.dirname(_这里))          # .dsh-switchman
_根 = os.path.dirname(_SW)                             # 工作区
V3 = os.path.join(_SW, "v3", "run")
模块目录 = os.path.join(V3, "模块")
宿主目录 = r"C:\Users\user\.dsh\profiles\desktop\node_modules\dsh-switchman\host"
事件目录 = os.path.join(_SW, "archive", "events")
本脚本 = _这里

散的三个目录 = (("run", os.path.join(_SW, "run")),
               ("tools", os.path.join(_SW, "tools")),
               ("watchdog", os.path.join(_SW, "watchdog")))

# 外审点名的「零调用」名单（照回执原文抄，不改名）
零调用名单 = {
    "写轴": ["clean", "修用量", "刷", "工作件行们"],
    "抽屉": ["列", "改格名", "日审", "日审清单", "核名", "目录", "记日审", "问"],
    "量具": ["check_tokenizer_rev", "quiet_verdict", "run_one", "run_one_db",
             "run_one_hybrid", "scan_umbilical", "停层", "自查", "跑三层", "造错"],
    "点头页": ["分项", "定一条", "定档", "尺五人话", "汇总对得上", "注销号", "渲染",
              "读作废", "读尺五", "读条目", "读点头", "转义"],
}

表四要点名 = ["组块", "_任务与基调", "_开工前", "_规则小节", "_打历史", "_兜底"]

_跳目录 = ("backups", "旧码", "快照", "__pycache__", "快照-", "backups-")


def 读(路):
    with io.open(路, encoding="utf-8", errors="replace") as f:
        return f.read()


def 相对(路):
    try:
        return os.path.relpath(路, _根).replace("\\", "/")
    except ValueError:
        return 路


def _走(底, 递归=True):
    出 = []
    if not os.path.isdir(底):
        return 出
    for 名 in sorted(os.listdir(底)):
        if 名 in _跳目录 or 名.startswith("."):
            continue
        路 = os.path.join(底, 名)
        if os.path.isdir(路):
            if 递归:
                出.extend(_走(路, 递归))
        else:
            出.append(路)
    return 出


def 活的源():
    """-> [(路, 文)]：谁可能叫别人。只收活的，不碰 backups/旧码/快照/work。"""
    路们 = []
    路们 += [p for p in _走(V3) if p.endswith(".py")]
    路们 += [p for p in _走(os.path.join(_SW, "run")) if p.endswith(".py")]
    路们 += [p for p in _走(os.path.join(_SW, "tools"), 递归=False) if p.endswith(".py")]
    路们 += [p for p in _走(os.path.join(_SW, "watchdog")) if p.endswith(".py")]
    if os.path.isdir(宿主目录):
        路们 += [p for p in glob.glob(os.path.join(宿主目录, "*.js"))
                if ".bak" not in os.path.basename(p) and not re.search(r"\.\d{8}", os.path.basename(p))]
    出 = []
    for p in 路们:
        if os.path.abspath(p) == 本脚本:
            continue
        try:
            出.append((p, 读(p)))
        except OSError:
            pass
    return 出


def 首行话(路):
    """文件头的注释或模块 docstring 的第一句，最多 120 字。"""
    try:
        文 = 读(路)
    except OSError:
        return "（读不到）"
    行们 = 文.splitlines()[:14]
    for 行 in 行们:
        s = 行.strip()
        if not s or s.startswith("#!"):
            continue
        if s.startswith("#"):
            s = s.lstrip("#").strip()
            s = re.sub(r"^-\*-.*?-\*-", "", s).strip()
            s = re.sub(r"^coding[:=]\s*\S+", "", s).strip()
            if s:
                return s[:120]
            continue
        m = re.match(r'^(?:[rubRUB]{0,2})("""|\'\'\')(.*)', s)
        if m:
            尾 = m.group(2).strip().rstrip('"').rstrip("'").strip()
            return (尾 or "（空 docstring）")[:120]
        if s.startswith(("import ", "from ", "def ", "class ", "#")):
            break
        break
    return "（无首行说明）"


def 散件们():
    出 = []
    for 目录名, 底 in 散的三个目录:
        if not os.path.isdir(底):
            continue
        for 名 in sorted(os.listdir(底)):
            路 = os.path.join(底, 名)
            if not (os.path.isfile(路) and 名.endswith(".py")):
                continue
            if os.path.abspath(路) == 本脚本:
                continue
            出.append((目录名, 名, 路))
    return 出


def 引用索引(源们):
    """stem -> ["相对路:行", …]，只认带启动/导入意味的行。"""
    索引 = {}
    for 路, 文 in 源们:
        for i, 行 in enumerate(文.splitlines(), 1):
            if not any(k in 行 for k in (".py", "import ", "调(", "python", "Popen", "subprocess", "require(")):
                continue
            索引.setdefault(路, []).append((i, 行))
    return 索引


def 查引用(stem, 行们):
    命中 = []
    for 路, 行们 in 行们.items():
        if os.path.basename(路) == stem + ".py":
            continue
        for i, 行 in 行们:
            if stem in 行:
                命中.append("%s:%d" % (相对(路), i))
                break
    return 命中


_日_RE = re.compile(r"(20\d{6}|20\d{2}-\d{2}-\d{2}|\d{2}-\d{2}(?!\d))")


def 分档建议(名, 首行, 命中, 改天=None):
    有日 = bool(_日_RE.search(名)) or bool(_日_RE.search(首行 or ""))
    停久了 = bool(改天) and (datetime.datetime.now() - 改天).days > 45
    if 有日 and not 命中:
        return "一次性现场（名字或首行带日期，且没人引用）"
    if 有日 and 命中:
        return "一次性现场但有引用，先看引用是不是历史遗留"
    if 命中:
        return "活工具（有人启动它）"
    if any(k in (首行 or "") for k in ("废", "旧", "退役", "挪走", "备份", "一次性")):
        return "该进备份（首行自己说是旧件）"
    if 停久了:
        return "可能是一次性现场（没人叫，文件停在 %s）" % 改天.strftime("%Y-%m-%d")
    return "待判（没有启动证据，要看宿主/快捷方式/文档）"


# ---------------------------------------------------------------- 表二补证

def _点名(节点):
    """把 Name/Attribute 链拼成点号串；认不出就回空。"""
    if isinstance(节点, ast.Name):
        return 节点.id
    if isinstance(节点, ast.Attribute):
        底 = _点名(节点.value)
        return (底 + "." + 节点.attr) if 底 else 节点.attr
    return ""


def _别名表(树):
    """本文件里 别名 -> 规范路径（'模块.抽屉'、'共用.册.抽屉'）。"""
    表 = {}
    for n in ast.walk(树):
        if isinstance(n, ast.ImportFrom):
            模 = n.module or ""
            for a in n.names:
                if a.name == "*":
                    continue
                表[a.asname or a.name] = (模 + "." + a.name) if 模 else a.name
        elif isinstance(n, ast.Import):
            for a in n.names:
                名 = a.asname or a.name.split(".")[0]
                表[名] = a.name if a.asname else a.name.split(".")[0]
    return 表


def 扫调用(源们):
    """一遍扫完全部活源，收两张表：直调（按函数名）与注册口（按别名）。

    为什么非得用 AST：纯按名字匹配会把 `生成.刷` 当成 `写轴.刷`、把 `问kimi.py` 自己的
    `问` 当成 `抽屉.问`。这里把 import 的别名解出来，只认真正解到那个模块的点号串。
    """
    直 = {}
    注册 = {}
    for 路, 文 in 源们:
        相 = 相对(路)
        if 相.endswith(".js"):
            continue
        try:
            树 = ast.parse(文)
        except SyntaxError:
            continue
        表 = _别名表(树)
        for n in ast.walk(树):
            if not isinstance(n, ast.Call):
                continue
            点 = _点名(n.func)
            if not 点:
                continue
            证据 = "%s:%d  %s" % (相, getattr(n, "lineno", 0), _点名(n.func))
            # ① 注册口
            if 点.endswith("注册.记") or 点.endswith("注册.记延迟"):
                参们 = n.args
                if 参们 and isinstance(参们[0], ast.Constant) and isinstance(参们[0].value, str):
                    别名 = 参们[0].value
                    注 = ""
                    if len(参们) > 1 and isinstance(参们[1], ast.Constant) and isinstance(参们[1].value, str):
                        注 = " → " + 参们[1].value       # 记延迟 的模块路径
                    注册.setdefault(别名, []).append(证据 + 注)
                continue
            if 点.endswith("调") or 点 == "调":
                参们 = n.args
                if 参们 and isinstance(参们[0], ast.Constant) and isinstance(参们[0].value, str):
                    注册.setdefault(参们[0].value, []).append(证据)
                continue
            # ② 直调
            段 = 点.split(".")
            if len(段) < 2:
                continue
            函 = 段[-1]
            根 = 段[0]
            解到 = 表.get(根, "")
            直.setdefault(函, []).append((相, getattr(n, "lineno", 0), 点, 解到))
    return 直, 注册


def 调证(名, 模, 直, 注册):
    """一个「零调用」函数的真证：注册口（别名）＋ 解到本模块的直调。"""
    击 = []
    for 证 in 注册.get(名, [])[:3]:
        击.append("注册口 " + 证)
    for 相, 行, 点, 解到 in 直.get(名, []):
        if 模 and ("/%s/" % 模) in ("/" + 相.replace("\\", "/") + "/"):
            continue
        if 相.endswith("测试.py") or "测试_" in 相 or "/测试/" in 相:
            continue
        if 解到.endswith("模块." + 模) or 解到.endswith("共用.册." + 模) or 解到.endswith(模):
            击.append("直调 %s:%d  %s（%s）" % (相, 行, 点, 解到))
    return 击


def 启动证据():
    """静态扫不到的「谁在叫它」：文档、桌面快捷方式、计划任务。

    外审说得对：光看「有没有 py 引用」判不了死活。`tools\\补语料.py` 是宿主链在叫，扫 py 找不到；
    反过来，只在 `.lnk` 或计划任务里出现的脚本，也扫 py 找不到。这里补三路。
    -> {stem: [证据, …]}
    """
    出 = {}

    def 记(stem, 证):
        出.setdefault(stem, []).append(证)

    # ① 文档：记忆四册 + 规则 + AGENTS.md + 常设目录
    文档们 = []
    for 底 in (os.path.join(_根, "记忆"), _根):
        if not os.path.isdir(底):
            continue
        for p in glob.glob(os.path.join(底, "*.md")):
            文档们.append(p)
    for p in 文档们:
        try:
            文 = 读(p)
        except OSError:
            continue
        for 行 in 文.splitlines():
            for m in re.finditer(r"([\w\u4e00-\u9fa5\-]+\.py)", 行):
                记(m.group(1)[:-3], "文档 %s" % 相对(p))
    # ② 桌面快捷方式：解出目标里提到的 .py / .exe
    桌面 = os.path.join(os.path.expanduser("~"), "Desktop")
    try:
        import win32com.client  # type: ignore

        壳 = win32com.client.Dispatch("WScript.Shell")
        for p in glob.glob(os.path.join(桌面, "**", "*.lnk"), recursive=True):
            try:
                目 = 壳.CreateShortCut(p).TargetPath or ""
                参 = 壳.CreateShortCut(p).Arguments or ""
            except Exception:
                continue
            for m in re.finditer(r"([\w\u4e00-\u9fa5\-]+\.py)", 目 + " " + 参):
                记(m.group(1)[:-3], "快捷方式 %s" % os.path.basename(p))
    except Exception:
        pass
    # ③ 计划任务
    try:
        import subprocess

        出文 = subprocess.run(["schtasks", "/query", "/fo", "csv", "/nh"],
                             capture_output=True, text=True, timeout=25,
                             errors="replace").stdout
        for 行 in 出文.splitlines():
            for m in re.finditer(r"([\w\u4e00-\u9fa5\-]+\.py)", 行):
                记(m.group(1)[:-3], "计划任务 %s" % 行.split(",")[0].strip('"')[:40])
    except Exception:
        pass
    return 出


# ---------------------------------------------------------------- 表四补料

def 抽函数(路, 名们):
    """-> [(名, 起始行, 结束行, 源, 字数)]，按文件里的顺序。"""
    文 = 读(路)
    行们 = 文.splitlines()
    树 = ast.parse(文)
    有 = {}
    for n in 树.body:
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name in 名们:
            源 = "\n".join(行们[n.lineno - 1:n.end_lineno])
            有[n.name] = (n.lineno, n.end_lineno, 源, len(源))
    出 = []
    for 名 in 名们:
        if 名 in 有:
            出.append((名,) + 有[名])
        else:
            出.append((名, 0, 0, "（没找到 %s）" % 名, 0))
    return 出


def 真实注入块():
    """从事件流里捞最近一次真注入块全文。"""
    候选 = []
    for p in sorted(glob.glob(os.path.join(事件目录, "*.jsonl"))):
        try:
            for 行 in io.open(p, encoding="utf-8", errors="replace"):
                if "【这壳要接着办的事】" not in 行:
                    continue
                try:
                    o = json.loads(行)
                except ValueError:
                    continue
                堆 = []

                def 收(v):
                    if isinstance(v, str):
                        堆.append(v)
                    elif isinstance(v, dict):
                        for x in v.values():
                            收(x)
                    elif isinstance(v, list):
                        for x in v:
                            收(x)

                收(o)
                for s in 堆:
                    if "【这壳要接着办的事】" in s and len(s) > 300:
                        候选.append((o.get("time") or 0, os.path.basename(p), s))
        except OSError:
            continue
    if not 候选:
        return None
    候选.sort(key=lambda x: x[0], reverse=True)
    t, 名, s = 候选[0]
    时刻 = (datetime.datetime.fromtimestamp(t / 1000).strftime("%Y-%m-%d %H:%M")
            if t else "时间不明")
    return {"时刻": 时刻, "来源": 名, "文": s, "条数": len(候选)}


# ---------------------------------------------------------------- 出 md

def md表(表头, 行们):
    出 = ["| " + " | ".join(表头) + " |", "|" + "|".join(["---"] * len(表头)) + "|"]
    for 行 in 行们:
        出.append("| " + " | ".join(str(x).replace("|", "\\|").replace("\n", " ") for x in 行) + " |")
    return "\n".join(出)


def 主(出路=None):
    源们 = 活的源()
    行们 = 引用索引(源们)
    散 = 散件们()
    段 = []
    段.append("# 外审补件 · 四张表缺的那两处（2026-11-29）\n")
    段.append("这是补件，不是重发。上一份《外审附件·四张表》里表三的「首行」列全空、文件名是 Python "
            "元组字面量，原因是旧脚本里 `首行注释()` 定义了却没被调用，文档又是手抄的。这一份由脚本直接"
            "生成，表三每一行都带首行说明和引用证据；表二补上「注册口字符串调用」的核对；表四把 "
            "`组块()` 和五个助手的源码、字数一起给出，另捞一次真实的注入块原文。\n")
    段.append("扫的活源：`v3\\run` 全部 py、`.dsh-switchman\\run`、`tools` 顶层、`watchdog`、宿主 "
            "`host\\*.js`（不吃 `.bak`／带日期的备份）。不含 `backups`／`旧码`／`快照`／`work`。\n")

    # ---- 表三
    段.append("\n## 表三 v2 · 散件逐件（带首行与引用）\n")
    段.append("共 %d 件。**「没人引用」不是归档依据**——`tools\\补语料.py` 就是活的（宿主链在叫），"
              "静态扫 py 找不到。所以引用那一列除了 py/js 引用，还补了三路静态表扫不到的启动证据："
              "文档（记忆四册、规则、AGENTS.md 里提到这个文件名）、桌面快捷方式解出来的目标与参数、"
              "计划任务里的命令行。三路都没有的，只说明「本机这三处没证据」，不等于没人叫。\n\n"
              "还有一处要打折扣：散件之间互相 import／Popen 会互相「点亮」——一串早死掉的脚本也能互相"
              "证明活着。所以「活工具」那一档还得看引用方自己活不活，脚本判不了这一层。\n" % len(散))
    启 = 启动证据()
    行们_表 = []
    无引用 = 0
    for 目录名, 名, 路 in 散:
        stem = 名[:-3]
        首 = 首行话(路)
        击 = 查引用(stem, 行们) + 启.get(stem, [])[:2]
        if not 击:
            无引用 += 1
        try:
            大小 = "%dK" % max(1, os.path.getsize(路) // 1024)
        except OSError:
            大小 = "?"
        改时刻 = datetime.datetime.fromtimestamp(os.path.getmtime(路))
        改 = 改时刻.strftime("%Y-%m-%d")
        行们_表.append([目录名, 名, 首, 大小, 改,
                      "、".join(击[:3]) + ("…共%d处" % len(击) if len(击) > 3 else "") if 击 else "（扫不到引用）",
                      分档建议(名, 首, 击, 改时刻)])
    段.append(md表(["目录", "文件名", "首行说明", "大小", "最后改", "被谁引用（最多列三处）", "分档建议"], 行们_表))
    段.append("\n扫不到任何引用的一共 %d 件。这 %d 件里哪些其实活着，只能看宿主配置、计划任务、"
              "桌面快捷方式和人工命令——静态表证明不了「没人叫」。\n" % (无引用, 无引用))

    # ---- 表二补证
    段.append("\n## 表二补证 · 那些「零调用」里，有几个其实在注册口 / 直调里\n")
    段.append("回执说零调用口该收成私件、别注册。这个方向我认，但判据得换一个：注册有三副面孔，"
              "静态扫 `模块.名` 只看得见一副。\n\n"
              "一是 `注册.记(\"别名\", 模块.函数)`，属性式，扫得着；"
              "二是 `注册.记延迟(\"别名\", \"模块.写轴\", \"工作件行们\", …)`——**模块名写在字符串里**，"
              "扫属性一辈子扫不到；"
              "三是 `共用.调(\"别名\", …)`，调用点只剩别名字符串。\n\n"
              "下面把他点名的 34 个零调用函数逐个查这三种形态（直调也算）。\n")
    全名 = []
    for 模, 名们 in 零调用名单.items():
        全名 += 名们
    直, 注册 = 扫调用(源们)
    误报 = []
    行们_表 = []
    for 模, 名们 in 零调用名单.items():
        for 名 in 名们:
            v = 调证(名, 模, 直, 注册)
            if v:
                误报.append("%s.%s" % (模, 名))
            行们_表.append([模, 名, "有" if v else "没查到",
                          "；".join(v[:2]) + ("…共%d处" % len(v) if len(v) > 2 else "") if v else ""])
    段.append(md表(["模块", "函数", "注册口或直调里有", "证据"], 行们_表))
    段.append("\n结论：%d 个里有 %d 个其实有调用者或有注册名%s。「静态扫到零调用就能砍」不成立——"
              "要先合成一张注册口索引（`注册.记`／`注册.记延迟` 的第二参 + `调(\"...\")` 的字面量），"
              "再判谁真没人叫。剩下那些确实查不到的，砍之前还得核宿主配置、计划任务、快捷方式和人工命令。\n"
              % (len(全名), len(误报),
                 "（" + "、".join(误报[:12]) + ("等" if len(误报) > 12 else "") + "）" if 误报 else ""))

    # ---- 表四
    段.append("\n## 表四补料 · 注入块到底搬了多少字\n")
    注入路 = os.path.join(模块目录, "注入", "__init__.py")
    字号 = os.path.join(模块目录, "注入", "__init__.py")
    段.append("源件：`%s`（%d 字节）。`组块()` 和五个助手函数体如下，字数按源文字符算，"
              "「搬运是否发生」看正文里有没有把源件正文原样拼进 `文`。\n"
              % (相对(注入路), os.path.getsize(注入路) if os.path.exists(注入路) else 0))
    抽 = 抽函数(字号, 表四要点名)
    行们_表 = []
    for 名, 起, 止, 源, 字 in 抽:
        行们_表.append([名, "L%d–L%d" % (起, 止) if 起 else "—", 字, 源.splitlines()[0].strip()[:80] if 源 else ""])
    段.append(md表(["函数", "行范围", "源码字数", "首行"], 行们_表))
    段.append("\n### 源码原文\n")
    for 名, 起, 止, 源, 字 in 抽:
        段.append("\n#### `%s`（%d 字，L%s–L%s）\n\n```python\n%s\n```\n"
                  % (名, 字, 起, 止, 源))
    样 = 真实注入块()
    if 样:
        段.append("\n### 一次真实注入块（%s，来源 `%s`，共捞到 %d 条候选取最新）\n\n"
                  "全文 %d 字。\n\n```text\n%s\n```\n"
                  % (样["时刻"], 样["来源"], 样["条数"], len(样["文"]), 样["文"]))
        段.append("\n这是从事件流里捞的旧样本（不是现在拼的）。要更新鲜的，下一次开门装配注入块时"
                  "现成就有一次，我留档再发。\n")
    else:
        段.append("\n### 一次真实注入块\n\n事件流里没捞到（`archive\\events\\*.jsonl` 里没有含"
                  "「【这壳要接着办的事】」的长字符串）。这一项只能等下一次真实注入时留档——"
                  "不拿拼的样本顶。\n")
    文 = "\n".join(段)
    出路 = 出路 or os.path.join(_根, "inbox", "夏沫", "二夏-外审补件-四张表-20261129.md")
    os.makedirs(os.path.dirname(出路), exist_ok=True)
    with io.open(出路, "w", encoding="utf-8", newline="\n") as f:
        f.write(文)
    print("散件 %d 件（扫不到引用 %d 件）" % (len(散), 无引用))
    print("零调用名单 %d 个，注册口误报 %d 个：%s" % (len(全名), len(误报), "、".join(误报) or "无"))
    print("表四抽出 %d/%d 个函数，合计 %d 字" % (sum(1 for x in 抽 if x[1]), len(表四要点名),
                                          sum(x[4] for x in 抽)))
    print("真实注入块：", "有（%s，%d 字）" % (样["时刻"], len(样["文"])) if 样 else "没捞到")
    print("写出 %d 字节 -> %s" % (len(文.encode("utf-8")), 相对(出路)))
    return 0


if __name__ == "__main__":
    出 = None
    if "--出" in sys.argv:
        i = sys.argv.index("--出")
        if i + 1 < len(sys.argv):
            出 = sys.argv[i + 1]
    sys.exit(主(出))
