# -*- coding: utf-8 -*-
"""第二件·页：把 11-26 那一段（01:05:57 → 2026-11-27 20:24:35）的页切出来。
轴行已经在、号是 A，段表认得上，这一趟就是照段界切页并把起止回填到轴上。"""
import datetime
import importlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, r".dsh-switchman\tools")
TZ = datetime.timezone(datetime.timedelta(hours=8))


def ms(s):
    return int(datetime.datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=TZ).timestamp() * 1000)


压迹 = importlib.import_module("压迹")
r = 压迹.切页("3954db17", ms("2026-11-26 01:05:57"), ms("2026-11-27 20:24:35"))
print("切页返回", r)
