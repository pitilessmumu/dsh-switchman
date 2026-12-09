# -*- coding: utf-8 -*-
"""_测锁.py：只测「自动重建锁」的陈旧判定，不建库、不碰 v3.db、不跑重建。

跑法（工作区根目录）：
    set PYTHONPATH=.dsh-switchman\v3\run
    set PYTHONUTF8=1
    .dsh-switchman\voice\.venv\Scripts\python.exe .dsh-switchman\run\_测锁.py

测完把造出来的锁删干净；进场时若已有一把真锁，原样留到最后再放回去。
"""
import io
import os
import subprocess
import sys
import time

from 共用.册 import 索引新旧 as 旧

锁 = 旧.路径.自动重建锁()
原锁 = None
try:
    if 锁.exists():
        with io.open(锁, encoding="utf-8", errors="replace") as f:
            原锁 = f.read()
except OSError:
    原锁 = None

失败 = 0


def 写(文本):
    with io.open(锁, "w", encoding="utf-8") as f:
        f.write(文本)


def 读():
    try:
        with io.open(锁, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


def 查(名, 得, 望):
    global 失败
    if 得 != 望:
        失败 += 1
    return "过" if 得 == 望 else "挂"


# 日志别真往自动重建.log 里写测试记录：收进一个口袋
真日志 = 旧._写日志
日志袋 = []


def 假日志(*a, **k):
    日志袋.append(a)


旧._写日志 = 假日志
try:
    # a) 死 pid + 刚刚 → 立刻陈旧，并且清得掉
    现在 = time.time()
    写("999999\n%.0f\n主测-死\n" % 现在)
    陈 = 旧._锁陈旧(999999, 现在)
    清 = 旧._清陈旧锁()
    剩 = 读()
    print("a 死pid: 陈旧=%s 清=%s 锁还在=%s → %s"
          % (陈, 清, 剩 is not None,
             查("a", (陈, 清, 剩 is None), (True, True, True))))

    # b) 自己的 pid + 刚刚 → 不算陈旧，也不许清
    现在 = time.time()
    写("%d\n%.0f\n主测-活\n" % (os.getpid(), 现在))
    活 = 旧._进程活着(os.getpid())
    陈 = 旧._锁陈旧(os.getpid(), 现在)
    清 = 旧._清陈旧锁()
    在 = 读() is not None
    print("b 活pid: 探活=%s 陈旧=%s 清=%s 锁还在=%s → %s"
          % (活, 陈, 清, 在,
             查("b", (活, 陈, 清, 在), (True, False, False, True))))

    # c) 空 / 乱码 → 不抛异常，按时间判
    接 = []
    try:
        写("")
        p1, t1, _ = 旧._读锁()
        接.append(("空", 旧._锁陈旧(p1, t1)))      # 起=0，时间判据成立
        写("这不是数字\n也不是数字\n")
        p2, t2, _ = 旧._读锁()
        接.append(("乱码", 旧._锁陈旧(p2, t2)))
        写("abc\n%.0f\n" % time.time())            # pid 读不出、时间新
        p3, t3, _ = 旧._读锁()
        接.append(("乱码pid+新时间", 旧._锁陈旧(p3, t3)))
        接.append(("乱码pid探活", 旧._进程活着(p3)))
        没抛 = True
    except Exception as e:
        没抛 = False
        print("c 异常: %s: %s" % (type(e).__name__, e))
    望 = [("空", True), ("乱码", True), ("乱码pid+新时间", False), ("乱码pid探活", False)]
    print("c 空/乱码: %s 没抛=%s → %s"
          % (" ".join("%s=%s" % x for x in 接), 没抛,
             查("c", (接, 没抛), (望, True))))

    # d) 真跑过又退出的进程（哪怕谁手里还攥着句柄）→ 判死
    子 = subprocess.Popen([sys.executable, "-c", "pass"])
    子.wait()
    time.sleep(0.2)
    死 = 旧._进程活着(子.pid)
    print("d 真退出进程: 探活=%s → %s" % (死, 查("d", 死, False)))
finally:
    旧._写日志 = 真日志
    # 收摊：自己造的锁删掉，进场时就有的真锁原样放回
    try:
        if 原锁 is None:
            if 锁.exists():
                锁.unlink()
        else:
            with io.open(锁, "w", encoding="utf-8") as f:
                f.write(原锁)
    except OSError as e:
        print("收摊失败：%s" % e)
        失败 += 1

print("结果：%s" % ("全过" if not 失败 else "挂了 %d 组" % 失败))
sys.exit(0 if not 失败 else 1)
