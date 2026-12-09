# coding: utf-8
"""刷后追查：那 5 个被跳过的现在是什么值，08:30 那两个参数长什么样。

只读。开跑：设好 PYTHONPATH 后 python .dsh-switchman\run\_验刷后2.py
"""
import os
import subprocess

from run.共用.册 import 生成, 路径, 抽屉

根 = os.fspath(路径.快捷方式树())
柜 = 抽屉.读()
条目 = 生成.拼清单(柜, "2026-11-01", 根=根)[0]
该段 = {e["path"]: e["段"] for e in 条目}
现有 = 生成.读参数(根, "2026-11-01")

for p, 段 in sorted(该段.items()):
    起 = 段.split("-")[0]
    if 起 in ("22:03", "22:57"):
        print("起 %s | 柜 %-16s | 盘上 %s" % (起, 段, 现有.get(p)))
        print("    %s" % os.path.basename(p))

_ps = (
    "$w = New-Object -ComObject WScript.Shell\n"
    "Get-ChildItem -LiteralPath '%s' -Recurse -Filter '*.lnk' -File |"
    " Where-Object { $_.Name -like '2026-11-01-08*' } |"
    " ForEach-Object { $_.Name + '  ||  ' + $w.CreateShortcut($_.FullName).Arguments }\n" % 根
)
出 = subprocess.run(["powershell.exe", "-NoProfile", "-Command", _ps],
                    capture_output=True, text=True, encoding="utf-8", errors="replace")
print("--- 08 点那几个的参数 ---")
for 行 in (出.stdout or "").splitlines():
    if 行.strip():
        print("  " + 行.strip())
