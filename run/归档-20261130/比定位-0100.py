# coding: utf-8
"""逐键对比：定位-before.json / 定位-after.json（云那一路），以及两份 -冻结.json。

用法：python 比定位-0100.py [冻结]
不给参数就是比云那一路（before/after 两个文件），给了就比冻结那一路。
"""
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
冻结 = "冻结" in sys.argv


def 读(名):
    p = os.path.join(HERE, "定位-%s%s.json" % (名, "-冻结" if 冻结 else ""))
    return json.load(io.open(p, encoding="utf-8"))


def 走(旧, 新, 路, 账):
    """一条一条比，记下不一样的地方（只记路径，不贴大段）。"""
    if type(旧) is not type(新):
        账.append("%s：类型 %s → %s" % (路, type(旧).__name__, type(新).__name__))
        return
    if isinstance(旧, dict):
        for k in sorted(set(旧) | set(新)):
            if k not in 旧:
                账.append("%s.%s：只在新" % (路, k))
            elif k not in 新:
                账.append("%s.%s：只在旧" % (路, k))
            else:
                走(旧[k], 新[k], "%s.%s" % (路, k), 账)
    elif isinstance(旧, list):
        if len(旧) != len(新):
            账.append("%s：长度 %d → %d" % (路, len(旧), len(新)))
        for i in range(min(len(旧), len(新))):
            走(旧[i], 新[i], "%s[%d]" % (路, i), 账)
    elif 旧 != 新:
        账.append("%s：%r → %r" % (路, 旧, 新))


旧 = 读("before")
新 = 读("after")
账 = []
if 冻结:
    走(旧["cases"], 新["cases"], "cases", 账)
    if 旧["prompt_sha1"] != 新["prompt_sha1"]:
        账.append("prompt_sha1：%s → %s" % (旧["prompt_sha1"], 新["prompt_sha1"]))
    else:
        print("prompt 指纹 %d 条逐字相同：%s" % (len(旧["prompt_sha1"]), " ".join(旧["prompt_sha1"])))
else:
    走(旧, 新, "", 账)

print("条目：%d 句 × (route + route_sect)" % len(旧["cases"] if 冻结 else 旧))
print("不一样的键：%d 处" % len(账))
for 一条 in 账:
    print("  · " + 一条)
if not 账:
    print("结论：逐字相同")
for i, 条 in enumerate(旧["cases"] if 冻结 else 旧):
    r = 条["route"]
    s = 条["route_sect"]
    print("  %d. %-8s %s ｜ track=%s cells=%d dates=%s skipped=%s ｜ 册=%s 节=%s 锚=%d skipped=%s"
          % (i + 1, 条["类"], 条["q"], r.get("track"), len(r.get("cells") or []), r.get("dates"),
             r.get("skipped"), s.get("book"), s.get("sects"), len(s.get("anchors") or []),
             s.get("skipped")))
