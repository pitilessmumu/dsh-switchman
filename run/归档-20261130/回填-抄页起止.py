# -*- coding: utf-8 -*-
"""历史回填 20261120-1932：按段表日志界逐段调 写轴.抄页起止（生产）。

只挑：会话属于主壳 aef2fa70、这一段已闭合、页目录 记忆\<天>\<目录> 真的存在。
非主壳、未完的段一律跳过并留理由。每段一条结果落 jsonl，控制台只打一行一行摘要。
"""
import datetime
import json
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3"))
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))

from 共用.册 import 段表  # noqa: E402
from 模块 import 写轴  # noqa: E402

主壳 = "aef2fa70"
账路 = os.path.join(根, ".dsh-switchman", "state", "轴改动账.jsonl")
果路 = os.path.join(根, ".dsh-switchman", "run", "回填-结果.jsonl")

账前行 = 0
if os.path.isfile(账路):
    with open(账路, encoding="utf-8") as f:
        账前行 = sum(1 for _ in f)

TZ = datetime.timezone(datetime.timedelta(hours=8))
结果 = []
for 天 in ("2026-11-19", "2026-11-20"):
    页根 = os.path.join(根, "记忆", 天)
    目录们 = sorted([d for d in os.listdir(页根) if os.path.isdir(os.path.join(页根, d))])
    for 行 in 段表.日志表(天):
        起, 止, 真末 = 行.get("起"), 行.get("止"), 行.get("真末")
        壳, 号 = str(行.get("壳") or ""), 行.get("号") or ""
        判 = {"天": 天, "段号": 号, "壳": 壳, "号源": 行.get("号源"),
              "段起字": 行.get("起字"), "段止字": 行.get("止字"), "真末字": 行.get("真末字")}
        if not 壳.startswith(主壳):
            判.update(跳过=True, 理由="非主壳（%s），不回填" % 壳)
            结果.append(判)
            continue
        if 行.get("未完") or 止 is None:
            判.update(跳过=True, 理由="这一段还开着（没有页可抄）")
            结果.append(判)
            continue
        起hhmm = datetime.datetime.fromtimestamp(int(起) // 1000, TZ).strftime("%H.%M")
        候选 = [d for d in 目录们 if d.startswith(起hhmm)]
        if len(候选) != 1:
            判.update(跳过=True, 理由="页目录对不上（起 %s，候选 %r）" % (起hhmm, 候选))
            结果.append(判)
            continue
        判["页目录"] = 候选[0]
        try:
            果 = 写轴.抄页起止(天, int(起), int(真末), 壳, 段号=号)
        except Exception as e:  # noqa: BLE001 —— 一段抛了记下来，接着下一段
            判.update(码=-1, 理由="抛异常 %s: %s" % (type(e).__name__, e))
            结果.append(判)
            print("%s %s 抛异常 %s: %s" % (天, 号, type(e).__name__, e))
            continue
        判.update(码=果.get("码"), 理由=果.get("理由"),
                  旧起=果.get("旧起"), 旧止=果.get("旧止"),
                  新起=果.get("新起"), 新止=果.get("新止"),
                  轴行=果.get("轴行"), 新行=果.get("新行"), 备份=果.get("备份"))
        结果.append(判)
        print("%s %s %s 码=%s 旧 %s-%s 新 %s-%s | %s"
              % (天, 号, 壳, 判["码"], 判["旧起"], 判["旧止"],
                 判["新起"], 判["新止"], 判["理由"]))

with open(果路, "w", encoding="utf-8") as f:
    for r in 结果:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

统计 = {}
for r in 结果:
    k = "跳过" if r.get("跳过") else r.get("码")
    统计[k] = 统计.get(k, 0) + 1
print("---")
print(json.dumps({"账前行数": 账前行, "统计": 统计}, ensure_ascii=False))
