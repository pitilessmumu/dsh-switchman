import os, sys, json
sys.path.insert(0, os.getcwd())
from run import 共用
def 看(名, 问题, *a):
    try:
        r = 共用.调(名, 问题, *a)
    except Exception as e:
        print(名, "炸了", type(e).__name__, e); return
    print("==", 名, 问题, "->", type(r).__name__)
    if isinstance(r, dict):
        for k, v in r.items():
            s = str(v)
            print("   ", k, "=", s[:70])
    else:
        print("   ", str(r)[:200])
看("时间片", "11月4号早上6点聊了什么")
看("时间片", "今天天气怎么样")
看("认格", "悬浮球是什么")
看("认节", "犯错和任务清单")
