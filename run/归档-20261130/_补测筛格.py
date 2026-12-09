# coding: utf-8
"""补测：把两遍对账里「外呼没问到」的道，按同一把尺子各补最多三次，补齐判格这一列。

为什么补：今天智谱长尾很重（25 秒上限下 17 道里有 8 道没问到），而「门开数」正是要比的数之一。
不补的话，两边门开差多少全看外呼抖没抖，筛子的功劳就说不清。补的规矩两边一样：
同题、同 25 秒、最多三次；补到的记进表，补不到的照旧记「没问到」。
只补判格（定位.route），不重跑生产检索——总分那列用原来那遍的数，跟补测无关。

落：_对账-筛关-补.out.txt / _对账-筛开-补.out.txt（原表不动）。
"""
import ast
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")]

from 共用.册 import 定位, 咀嚼  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import 分拣尺  # noqa: E402

临 = os.path.dirname(os.path.abspath(__file__))
档到名 = None


def 读(名):
    p = os.path.join(临, 名)
    rows = []
    with open(p, encoding="utf-8") as f:
        头 = f.readline().rstrip("\n").split("\t")
        for ln in f:
            ln = ln.rstrip("\n")
            if not ln:
                continue
            rows.append(dict(zip(头, ln.split("\t"))))
    return 头, rows


def 写(名, 头, rows):
    p = os.path.join(临, 名)
    with open(p, "w", encoding="utf-8") as f:
        f.write("\t".join(头) + "\n")
        for r in rows:
            f.write("\t".join(str(r.get(k, "")) for k in 头) + "\n")


def 补一行(r):
    q = r["q"]
    嚼过 = 咀嚼.嚼(q)
    定向 = 咀嚼.分析(嚼过)
    for 次 in range(1, 4):
        rr = 定位.route(q, 嚼过=嚼过, 定向=定向, 告警=[])
        if rr.get("外呼") != "问了":
            continue
        cs = 定位.cells()
        名表 = {c["anchor"]: c["head"] for c in cs}
        判名 = [分拣尺.净(名表.get(a, a)) for a in (rr.get("cells") or [])]
        判格 = [分拣尺.翻名(x) for x in 判名]
        真 = set()
        if r.get("真值格"):
            try:
                真 = set(ast.literal_eval(r["真值格"]))
            except Exception:
                真 = set()
        r["外呼"] = "问了"
        r["track"] = rr.get("track") or "-"
        r["判出名"] = repr(判名)
        r["判出格"] = repr([x for x in 判格 if x])
        r["旧名无对应"] = repr([x for x in 判格 if x is None])
        r["判对"] = str(bool(set(x for x in 判格 if x) & 真))
        r["补测"] = "第%d次" % 次
        return True
    return False


def 一遍(名前, 出后):
    global 档到名
    头, rows = 读(名前)
    if "补测" not in 头:
        头 = 头 + ["补测"]
    缺 = [r for r in rows if r.get("外呼") != "问了"]
    print("%s：没问到 %d 道，补测中" % (名前, len(缺)))
    for r in 缺:
        ok = 补一行(r)
        print("  %02s %s %s" % (r.get("序"), "补到" if ok else "还是没问到", r["q"][:30]))
        sys.stdout.flush()
    写(出后, 头, rows)
    return rows


def main():
    import io
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    os.environ["DSH_候选筛"] = "0"
    关 = 一遍("_对账-筛关.out.txt", "_对账-筛关-补.out.txt")
    os.environ["DSH_候选筛"] = "1"
    开 = 一遍("_对账-筛开.out.txt", "_对账-筛开-补.out.txt")
    for 名, rows in (("关门开", 关), ("开门开", 开)):
        门 = [r for r in rows if r.get("该进抽屉") == "True" and r.get("外呼") == "问了"]
        print("%s：门开 %d/16" % (名, len(门)))


if __name__ == "__main__":
    main()
