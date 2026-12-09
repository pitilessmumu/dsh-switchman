# -*- coding: utf-8 -*-
"""行尾体检：splitlines 与 split('\\n') 各数多少，差在哪一行。

只读。用法：python tools\\行尾-20261113.py
"""
from pathlib import Path

WS = Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
V3 = WS / ".dsh-switchman" / "v3"
件 = ["run\\共用\\册\\页.py", "run\\共用\\册\\路径.py", "run\\共用\\册\\重建索引.py",
      "run\\共用\\册\\弯.py", "run\\main\\main.py"]
for f in 件:
    t = (V3 / f).read_text(encoding="utf-8")
    a = t.splitlines()
    b = t.split("\n")
    print("%-28s splitlines=%d  split(\\n)=%d  CR=%d  LF=%d" % (
        f.replace("\\", "/"), len(a), len(b), t.count("\r"), t.count("\n")))
    if len(a) != len(b):
        # 找出只含孤立 \r 的行，报前 3 处
        孤 = [i + 1 for i, x in enumerate(b) if "\r" in x.strip("\r")]
        print("   含孤立 \\r 的行（按 split(\\n) 计）:", 孤[:6], "共", len(孤))
        if 孤:
            i = 孤[0]
            print("   第 %d 行前 120 字: %r" % (i, b[i - 1][:120]))
