# coding: utf-8
"""刷完 11-01 的标签之后，核三件事：干跑还剩几条、参数抽样对不对、锚补上没有。

只读。开跑：设好 PYTHONPATH 后 python .dsh-switchman\run\_验刷后.py
"""
import os
import subprocess

from run.共用.册 import 生成, 路径

根 = os.fspath(路径.快捷方式树())

果 = 生成.刷("2026-11-01", 干跑=True, 跳过=("22:03", "22:57"))
print("刷完干跑：多 %d，缺 %d，跳过 %d，跳过明细 %s"
      % (len(果["多"]), len(果["缺"]), len(果.get("跳过们") or []),
         sorted(果.get("跳过们") or [])))
for e in 果["缺明细"]:
    print("  还缺 %s  %s（盘上 %s）" % (e["段"], os.path.basename(e["path"]), e["盘上段"]))

_ps = (
    "$w = New-Object -ComObject WScript.Shell\n"
    "Get-ChildItem -LiteralPath '%s' -Recurse -Filter '2026-11-01-0830-*.lnk' -File |"
    " ForEach-Object { $w.CreateShortcut($_.FullName).Arguments }\n" % 根
)
出 = subprocess.run(["powershell.exe", "-NoProfile", "-Command", _ps],
                    capture_output=True, text=True, encoding="utf-8", errors="replace")
print("参数抽样（08:30 那两个）：")
for 行 in (出.stdout or "").splitlines():
    if 行.strip():
        print("  " + 行.strip())
