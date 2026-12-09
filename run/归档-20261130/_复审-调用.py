# -*- coding: utf-8 -*-
"""复审用：直接走 共用.调 调 认格 / 认节 / 时间片，看回报与异常。只读。"""
import json
import os
import sys

v3 = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3"
sys.path.insert(0, v3)
sys.path.insert(0, os.path.join(v3, "run"))
os.chdir(v3)
import 共用  # noqa: E402

for 名, 参数 in (("认格", ("换壳的时候要注意什么",)),
                 ("认节", ("犯错和任务清单",)),
                 ("时间片", ("11月4号早上6点聊了什么",)),
                 ("时间片", ("11月4号早上6点聊了什么", False))):
    try:
        r = 共用.调(名, *参数)
        s = json.dumps(r, ensure_ascii=False) if isinstance(r, dict) else repr(r)
        print("%s%r -> %s" % (名, 参数, s[:500]))
    except Exception as e:
        print("%s%r -> 异常 %s: %s" % (名, 参数, type(e).__name__, e))
print("能调名字数 =", len(共用.清单()["能调"]))
