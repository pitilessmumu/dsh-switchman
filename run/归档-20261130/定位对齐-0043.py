# coding: utf-8
"""定位对齐：同一批输入各跑一次 route()/route_sect()，结果落成 JSON；搬前搬后逐键比。

用法：python 定位对齐-0043.py <before|after> [--云] [--冻结]
  --云     真问智谱（慢、会超时；一批只跑一次）
  --冻结   把 外呼.chat 换成写死的回话（毫秒级、可复现），同时记下每条 prompt 的 sha1
两次都给就两样都跑。没给就当 --冻结。

冻结那一路证明的是「搬完以后，同样的回话喂进去，出来的结果和问句一字不差」；
云那一路证明的是「真模型面前还是这个样」——但模型自己会飘，逐字相同只能靠冻结那一路。
"""
import hashlib
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
V3 = os.path.join(W, ".dsh-switchman", "v3")
sys.path.insert(0, V3)

import route  # noqa: E402
from run.共用.册 import 外呼  # noqa: E402

CASES = [
    ("抽屉格", "换壳的时候要注意什么"),
    ("时间", "昨天下午三点在干什么"),
    ("常设某册某节", "规矩里关于日审怎么说的"),
    ("杂问", "今天天气怎么样"),
]

HERE = os.path.dirname(os.path.abspath(__file__))
真chat = 外呼.chat


def 冻结chat(prompt, timeout=60, temperature=0.2):
    """按 prompt 认出是哪一道，回一句写死的、格式合法的答案。"""
    if "工具抽屉" in prompt:
        return "1. 2"
    if "分成四册" in prompt:
        return "1. 1"
    if "这一册里的" in prompt:
        return "1. 2"
    raise AssertionError("冻结chat 不认识这段 prompt：%s" % prompt[:80])


def 跑(tag):
    out = []
    for 类, q in CASES:
        print("跑：%s / %s" % (类, q), flush=True)
        r = route.route(q)
        s = route.route_sect(q)
        out.append({"类": 类, "q": q, "route": r, "route_sect": s})
        print("  route.track=%s cells=%d dates=%s skipped=%s | sect.book=%s sects=%s skipped=%s"
              % (r.get("track"), len(r.get("cells") or []), r.get("dates"), r.get("skipped"),
                 s.get("book"), s.get("sects"), s.get("skipped")), flush=True)
    return out


def 存(out, 名):
    p = os.path.join(HERE, "定位-%s.json" % 名)
    io.open(p, "w", encoding="utf-8", newline="").write(
        json.dumps(out, ensure_ascii=False, indent=2, sort_keys=True))
    print("写到", p, flush=True)


tag = sys.argv[1] if len(sys.argv) > 1 else "before"
要云 = "--云" in sys.argv
要冻 = "--冻结" in sys.argv or not 要云

if 要云:
    外呼.chat = 真chat
    存(跑(tag), tag)
    print("云那一路退：看得见上面每条的口径", flush=True)

if 要冻:
    篮子 = []

    def 记chat(prompt, timeout=60, temperature=0.2):
        篮子.append(hashlib.sha1(prompt.encode("utf-8")).hexdigest()[:12])
        return 冻结chat(prompt, timeout, temperature)

    外呼.chat = 记chat
    out = 跑(tag)
    存({"cases": out, "prompt_sha1": 篮子}, tag + "-冻结")
    print("冻结那一路：%d 次外呼，prompt 指纹 %s" % (len(篮子), " ".join(篮子)), flush=True)
