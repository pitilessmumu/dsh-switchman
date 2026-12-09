# coding: utf-8
"""内容比对（新门二）：把轴行上的骨头拆出来，去这一段的压缩摘要里对，出四档。

只管判与记账，不管取数：摘要由调用方按「这一刀的轴摘要引用」取来递进来，这里不按日期猜、
也不按壳去翻最新一条。（2026-12-09 木木定：门一先锁轴页，锁上了才谈这一段的摘要。）

口径（2026-12-09 20:30–23:20 木木定，G、哈基米都判过）：
  · 骨头只从「做了什么」「停在哪」两栏拆；「聊了什么」不拆——聊天那些事本来不进摘要。
  · 拆出 N 根，去摘要里认到 M 根；只报两个数加一句归属，成因由人拿原文页定。
  · 绿 = M==N；红 = 三栏全空（轴空）；跳过 = 有字却拆不出骨头（无可比骨头，不是第五档、不是红，
    下一轮不补也不追）；黄-挂错 = M==0；黄-写漏 = 0<M<N。
判据先严后宽：正向包含先试；包含不上再用二字组重合度兜一层，免得措辞差异把正常段误杀。
"""
import json
import os
import re
import tempfile

档们 = ("绿", "红", "黄-挂错", "黄-写漏", "跳过")

_断句 = re.compile(r"[；;。\n]+")
_骨符 = "◆"
_洗 = re.compile(r"[\s，,、。；;：:！!？?（）()「」【】\[\]“”\"'`]+")
# 兜底那层的门槛。2026-12-10 00:35 拿 12-09 C 段真摘要标定：0.6 只认 5/11，可摘要里确实有
# 「缩口」「292」「627」这些（换成自己的说法了），是误杀；0.45 认 8/11，剩下三根里两根「四刀…」
# 摘要里一个「四刀」都没有，是真的没写。0.4 不再多认，所以取 0.45。这是记账闸，不是拦人的闸：
# 宁可多报一笔黄让人去看原文页，也不要把没写的东西算成写过了。
_兜底线 = 0.45


def _断(文):
    """按分号/句号/换行断句，但括号里的不劈开。

    2026-12-10 00:28 真摘要干跑逮到：「门一放松成「在一块」（同壳＋判配对；查实生产无读者）」被
    从括号中间劈成两根，两根都跟摘要对不上，白白记一笔黄。括号里那个分号不是一件事的边界。
    """
    出, 缓, 深 = [], [], 0
    for ch in str(文 or ""):
        if ch in "（(":
            深 += 1
        elif ch in "）)" and 深:
            深 -= 1
        if 深 == 0 and ch in "；;。\n":
            出.append("".join(缓))
            缓 = []
            continue
        缓.append(ch)
    出.append("".join(缓))
    return 出



def _净(文):
    return _洗.sub("", str(文 or ""))


def _二字组(文):
    t = _净(文)
    return {t[i:i + 2] for i in range(len(t) - 1)} if len(t) >= 2 else set()


def _近(骨, 摘净, 摘组):
    """一根骨头算不算被摘要接住：先看整串包含，再看二字组重合度。"""
    净 = _净(骨)
    if not 净:
        return False
    if 净 in 摘净:
        return True
    组 = _二字组(骨)
    if not 组 or not 摘组:
        return False
    return len(组 & 摘组) / float(len(组)) >= _兜底线


def 拆骨(栏们, 最短=4):
    """从轴行的两栏里拆骨头；栏们可以是 dict（做了什么/停在哪），也可以是那两栏的正文串。

    只拆两栏；每栏按分号/句号断，断出来的碎句去掉太短的（默认少于 4 个字丢掉，那不是一件事），
    去重、保持出现顺序。返回骨头列表。
    """
    if isinstance(栏们, dict):
        文 = "\n".join(str(栏们.get(k) or "") for k in ("做了什么", "停在哪"))
    else:
        文 = str(栏们 or "")
    # 2026-12-10 00:14 木木：写轴时骨头之间用 ◆ 隔开（习惯定死：逗号没说完、句号说完、句号落正本
    # 前换成 ◆）。拆骨先认 ◆；老轴没有 ◆，退回按分号/句号断，历史段照样能拆。
    # 2026-12-10 00:30 踩到：正文里提到「句号→◆」「先认 ◆」也会命中，把一整句劈成两半。所以
    # 只认真像分隔符的写法：两边带空格的，或者三处以上；孤零零挨着标点的 ◆ 当正文。
    if re.search(r"\s%s\s" % _骨符, 文) or 文.count(_骨符) >= 3:
        段们 = 文.split(_骨符)
    else:
        段们 = _断(文)
    们, 见过 = [], set()
    for 段 in 段们:
        句 = 段.strip()
        if len(_净(句)) < 最短:
            continue
        k = _净(句)
        if k in 见过:
            continue
        见过.add(k)
        们.append(句)
    return 们


def 比(骨头们, 摘要文本):
    """拿骨头逐根去摘要里认。返回 (认到的骨头, 没认到的骨头)。"""
    if isinstance(骨头们, str):
        骨头们 = 拆骨(骨头们)
    摘净, 摘组 = _净(摘要文本), _二字组(摘要文本)
    中, 丢 = [], []
    for 骨 in 骨头们:
        (中 if _近(骨, 摘净, 摘组) else 丢).append(骨)
    return 中, 丢


def 判(轴栏们, 摘要文本):
    """一段的结论：{"档","N","M","缺":[...],"轴空":bool,"为什么"}。

    档只有五种：绿 / 红 / 黄-挂错 / 黄-写漏 / 跳过。红专指「轴空」（三栏都没字），不是「拆不出骨头」。
    """
    # 「轴空」看的是三栏全空：只写了聊天的行也算有内容，只是拆不出骨头（落「跳过」），不算红。
    有字 = any(str((轴栏们 or {}).get(k) or "").strip()
              for k in ("做了什么", "聊了什么", "停在哪")) \
        if isinstance(轴栏们, dict) else bool(str(轴栏们 or "").strip())
    骨头 = 拆骨(轴栏们)
    N = len(骨头)
    if N == 0:
        if 有字:
            return {"档": "跳过", "N": 0, "M": 0, "缺": [], "轴空": False,
                    "为什么": "有字但拆不出骨头：无可比骨头，不是第五档、不是红"}
        return {"档": "红", "N": 0, "M": 0, "缺": [], "轴空": True,
                "为什么": "轴空：三栏都没字，占位没内容，该补"}
    中, 丢 = 比(骨头, 摘要文本)
    M = len(中)
    if M == N:
        档, 为什么 = "绿", "拆出 %d、对上 %d" % (N, M)
    elif M == 0:
        档, 为什么 = "黄-挂错", "拆出 %d、对上 0，疑似挂错段" % N
    else:
        档, 为什么 = "黄-写漏", "拆出 %d、对上 %d，疑似写漏" % (N, M)
    return {"档": 档, "N": N, "M": M, "缺": 丢, "轴空": False, "为什么": 为什么}


# ---------------------------------------------------------------- 引用与结论账
# 门二拆成三件：引用（这一刀配哪一段的摘要）、比对（上面那节）、结论账（判完写一行）。
# 取摘要文本那一步要读会话日志，留给宿主把引用与摘要一起递进来；这里只管记与读。
引用目 = os.path.join("state", "摘要引用")
结论账 = os.path.join("state", "门二.jsonl")


def _原子写(path, 文):
    目 = os.path.dirname(path)
    if 目:
        os.makedirs(目, exist_ok=True)
    临 = tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="\n",
                                     dir=目 or ".", prefix=".tmp-", delete=False)
    try:
        临.write(文)
        临.close()
        os.replace(临.name, path)
    finally:
        if os.path.exists(临.name):
            os.remove(临.name)


def _引名(天, 段起毫秒, 会话):
    return "%s-%d-%s.json" % (str(天), int(段起毫秒), str(会话 or "")[:8])


def 记引用(根, 天, 段起毫秒, 会话, 摘要序号, 段起="", 现在=None):
    """记下「这一刀配的是哪一段的摘要」：天、段起毫秒、会话、回执上的摘要序号。

    幂等：同一段重记就覆盖（同一刀的引用只有一份）。摘要序号用回执上的，不是 start+2 现算的。
    """
    import datetime
    中 = {"天": str(天), "段起毫秒": int(段起毫秒), "段起": str(段起 or ""),
          "会话": str(会话 or "")[:8], "摘要序号": int(摘要序号),
          "写于": (现在 or datetime.datetime.now()).isoformat(timespec="seconds")}
    p = os.path.join(str(根), 引用目, _引名(天, 段起毫秒, 会话))
    _原子写(p, json.dumps(中, ensure_ascii=False) + "\n")
    return 中


def 读引用(根, 天, 段起毫秒, 会话):
    """读回那一刀的引用；没有就回 None（没写成＝这一趟没跑，不按壳去翻最新一条）。"""
    p = os.path.join(str(根), 引用目, _引名(天, 段起毫秒, 会话))
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def 记结论(根, 结论, 天, 段起毫秒, 会话, 现在=None):
    """把门二的结论追一行到账上（只记账、不拦、不改轴）。"""
    import datetime
    行 = {"天": str(天), "段起毫秒": int(段起毫秒), "会话": str(会话 or "")[:8],
          "档": 结论.get("档"), "N": 结论.get("N"), "M": 结论.get("M"),
          "缺": list(结论.get("缺") or []), "为什么": 结论.get("为什么"),
          "写于": (现在 or datetime.datetime.now()).isoformat(timespec="seconds")}
    p = os.path.join(str(根), 结论账)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(行, ensure_ascii=False) + "\n")
    return 行


def 取结论(根, 天, 段起毫秒, 会话):
    """读回这一段最后那条结论；没有回 None（下一轮开局只照账办，没账的不追）。"""
    p = os.path.join(str(根), 结论账)
    末 = None
    try:
        with open(p, encoding="utf-8") as f:
            for l in f:
                try:
                    行 = json.loads(l)
                except ValueError:
                    continue
                if (str(行.get("天")) == str(天) and int(行.get("段起毫秒") or -1) == int(段起毫秒)
                        and str(行.get("会话") or "") == str(会话 or "")[:8]):
                    末 = 行
    except OSError:
        return None
    return 末
