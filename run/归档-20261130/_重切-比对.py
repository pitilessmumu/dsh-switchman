# coding: utf-8
"""逐天比对：真页 记忆\\<天>  vs  新切 _重切页\\<天>。

三张单子：只在真 / 只在新 / 同名文件 sha256 不同。
另查反常：新页面文件 0 字节、段目录缺份、新段总字数为 0、同名段新字数明显少于真（<75%）。
用法：python _重切-比对.py [天 ...]   不给天就 13 天全比。
"""
import hashlib
import io
import json
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
真根 = os.path.join(根, "记忆")
新根 = os.path.join(根, ".dsh-switchman", "tools", "_重切页")
输出根 = os.path.join(新根, "_比对")


def 哈希(路):
    with open(路, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def 字数(路):
    try:
        return len(io.open(路, encoding="utf-8").read())
    except Exception:
        return -1


def 看一天(天):
    真 = os.path.join(真根, 天)
    新 = os.path.join(新根, 天)
    报 = {"天": 天, "只在真": [], "只在新": [], "不一样": [], "反常": [], "段字": {}}
    if not os.path.isdir(新):
        报["反常"].append("新切目录不存在：%s" % 新)
        return 报
    真段 = sorted(x for x in os.listdir(真) if os.path.isdir(os.path.join(真, x)))
    新段 = sorted(x for x in os.listdir(新) if os.path.isdir(os.path.join(新, x)))
    报["真段数"], 报["新段数"] = len(真段), len(新段)
    报["只在真"] = [x for x in 真段 if x not in 新段]
    报["只在新"] = [x for x in 新段 if x not in 真段]

    for 段 in 新段:
        目录 = os.path.join(新, 段)
        件们 = sorted(os.listdir(目录))
        if len(件们) != 3:
            报["反常"].append("%s 只有 %d 份：%s" % (段, len(件们), "、".join(件们)))
        总字 = 0
        for 件 in 件们:
            路 = os.path.join(目录, 件)
            字 = 字数(路)
            总字 += max(字, 0)
            if os.path.getsize(路) == 0:
                报["反常"].append("%s\\%s 是 0 字节" % (段, 件))
        报["段字"][段] = 总字
        if 总字 == 0:
            报["反常"].append("%s 三份合计 0 字" % 段)

    for 段 in 真段:
        if 段 not in 新段:
            continue
        for 件 in sorted(os.listdir(os.path.join(真, 段))):
            真路 = os.path.join(真, 段, 件)
            if not os.path.isfile(真路):
                continue
            新路 = os.path.join(新, 段, 件)
            if not os.path.isfile(新路):
                报["不一样"].append({"段": 段, "件": 件, "情": "新缺这份"})
                continue
            if 哈希(真路) != 哈希(新路):
                报["不一样"].append({"段": 段, "件": 件, "真字": 字数(真路), "新字": 字数(新路),
                                     "情": "哈希不同"})
        if 段 in 报["段字"]:
            真字 = sum(max(字数(os.path.join(真, 段, f)), 0) for f in os.listdir(os.path.join(真, 段))
                      if os.path.isfile(os.path.join(真, 段, f)))
            新字 = 报["段字"][段]
            if 真字 > 0 and 新字 < 真字 * 0.75:
                报["反常"].append("%s 新 %d 字 < 真 %d 字的 75%%" % (段, 新字, 真字))
    return 报


天们 = sys.argv[1:] or ["2026-11-%02d" % i for i in range(1, 14)]
for 天 in 天们:
    报 = 看一天(天)
    报["不一样"].sort(key=lambda x: (x["段"], x["件"]))
    os.makedirs(输出根, exist_ok=True)
    with open(os.path.join(输出根, "%s.json" % 天), "w", encoding="utf-8") as fh:
        json.dump(报, fh, ensure_ascii=False, indent=1)
    print("== %s 真段=%s 新段=%s 只在真=%d 只在新=%d 不一样=%d 反常=%d"
          % (天, 报.get("真段数"), 报.get("新段数"), len(报["只在真"]), len(报["只在新"]),
             len(报["不一样"]), len(报["反常"])))
    if 报["只在真"]:
        print("   只在真：" + "、".join(报["只在真"]))
    if 报["只在新"]:
        print("   只在新：" + "、".join(报["只在新"]))
    for x in 报["不一样"][:12]:
        print("   不一样：%s\\%s 真%s字/新%s字 %s" % (x["段"], x["件"], x.get("真字"), x.get("新字"), x["情"]))
    if len(报["不一样"]) > 12:
        print("   不一样：…共 %d 条" % len(报["不一样"]))
    for x in 报["反常"]:
        print("   反常：" + x)
print("done")
