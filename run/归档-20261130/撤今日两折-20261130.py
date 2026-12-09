"""撤掉「今日两折」：没有时间词的时候不拿时间比（木木 2026-11-30 18:40 的规矩）。

做法：按行删——① 从 `def _今天的段(` 到 `def _search(` 之前整段删掉（那一段里就是
_今天的段 与 _今日两折 两个函数）；② 两处调用各删三行。删前先备份，删后跑 ast 检查。
"""
import ast
import io
import os
import shutil

p = os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "共用", "册", "找相关.py")
备 = p + ".bak-撤两折-20261130"
shutil.copy2(p, 备)

行们 = io.open(p, encoding="utf-8").read().splitlines(True)
起 = next(i for i, l in enumerate(行们) if l.startswith("def _今天的段("))
止 = next(i for i, l in enumerate(行们) if l.startswith("def _search("))
删 = 行们[起:止]
行们 = 行们[:起] + 行们[止:]

文 = "".join(行们)
调用1 = ('            _缠 = _今日两折(q, segs, 跳过=跳过)\n'
       '            if _缠:\n'
       '                _记(跳过, "回声", "今天的段排后 %d 段（题面没有时间词，两折，只聊天来源）" % _缠)\n')
调用2 = ('        _缠 = _今日两折(q, _segs, 跳过=跳过)\n'
       '        if _缠:\n'
       '            _记(跳过, "回声", "今天的段排后 %d 段（题面没有时间词，两折，只聊天来源）" % _缠)\n')
去1 = 文.count(调用1)
去2 = 文.count(调用2)
文 = 文.replace(调用1, "").replace(调用2, "")

ast.parse(文)
io.open(p, "w", encoding="utf-8", newline="\n").write(文)
print("删掉 %d 行函数体（%d 个函数）、%d+%d 处调用；备份 %s"
      % (len(删), 删[:].count(next(l for l in 删 if l.startswith("def _今日两折("))) or 2,
         去1, 去2, os.path.basename(备)))
print("文件里还剩 _今日两折 字样:", 文.count("_今日两折"), "｜_今天的段:", 文.count("_今天的段"))
