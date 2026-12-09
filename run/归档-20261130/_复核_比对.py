# -*- coding: utf-8 -*-
"""复审用：两份结果 json 的递归逐键对账（比 res 全树 + err，不比 秒/跳过）。

用法：
    python _复核_比对.py 左.json 右.json [--不管跳过]
说明：左/右 是 tools 下的文件名或全路径。
"""
import io
import json
import os
import sys

T = os.path.dirname(os.path.abspath(__file__))


def 读(p):
    if not os.path.isabs(p):
        p = os.path.join(T, p)
    return json.load(io.open(p, encoding="utf-8"))


忽略 = set()


def 走(a, b, 路, 差, 深=0):
    if type(a) is not type(b):
        差.append((路, "类型不同 %s vs %s" % (type(a).__name__, type(b).__name__)))
        return
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            p = 路 + "/" + str(k)
            if k in 忽略:
                continue
            if k not in a:
                差.append((p, "右边多这个键"))
            elif k not in b:
                差.append((p, "右边缺这个键"))
            else:
                走(a[k], b[k], p, 差, 深 + 1)
    elif isinstance(a, list):
        if len(a) != len(b):
            差.append((路, "长度 %d vs %d" % (len(a), len(b))))
        for i in range(min(len(a), len(b))):
            走(a[i], b[i], "%s[%d]" % (路, i), 差, 深 + 1)
    else:
        if a != b:
            差.append((路, "%r vs %r" % (a if not isinstance(a, str) or len(a) < 80 else a[:80],
                                        b if not isinstance(b, str) or len(b) < 80 else b[:80])))


def main():
    if "--不管跳过" in sys.argv:
        忽略.add("跳过")
    av = [x for x in sys.argv[1:] if not x.startswith("--")]
    左, 右 = 读(av[0]), 读(av[1])
    print("左=%s 右=%s" % (av[0], av[1]))
    print("条数 %d / %d | key 同: %s" % (len(左), len(右), set(左) == set(右)))
    if set(左) != set(右):
        print("  只左有:", sorted(set(左) - set(右)), "只右有:", sorted(set(右) - set(左)))
    总 = 0
    for k in 左:
        if k not in 右:
            continue
        差 = []
        ea, eb = 左[k].get("err"), 右[k].get("err")
        if ea != eb:
            差.append(("<err>", "%r vs %r" % (ea, eb)))
        走(左[k].get("res"), 右[k].get("res"), "", 差)
        if 差:
            总 += len(差)
            print(" · %s 差 %d 处" % (k, len(差)))
            for p, why in 差[:6]:
                print("     %s —— %s" % (p[:110], why))
    print("不同处合计:", 总)


if __name__ == "__main__":
    main()
