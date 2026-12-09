"""试一把「像分词器那样切问」（第 68 条的候选做法）。

不调模型、不许语义：全按规则和词典切——
  一、按句末标点断句（。！？；换行）；
  二、每句判它是不是「问句」：带问号、句末是「吗／呢」，或者句子里有疑问词；
  三、问句里的那些词（换壳／提醒／到哪条线）当实体保留，整句拿去做查询；
  四、一句问句都没有，就退回最后一句长的（他习惯把要问的放最后）。

这里只试，不改 找相关；结果对得上再接进去。
"""
import sys
import io
import re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 找相关  # noqa: E402

断句 = re.compile(r"[。！？；\n]+")
疑问词 = ("多少", "几", "哪", "怎么", "什么", "是不是", "能不能", "要不要", "有没有",
          "对不对", "行不行", "咋", "多久", "多远", "几个", "谁")


def 切句(文):
    出 = []
    for 片 in 断句.split(str(文 or "")):
        片 = 片.strip(" ，,、")
        if 片:
            出.append(片)
    return 出


def 是问句(句):
    if "？" in 句 or "?" in 句:
        return True
    if 句.endswith(("吗", "呢")):
        return True
    return any(w in 句 for w in 疑问词)


def 切问(q):
    """→ (拿去做查询的那一两句, 全部切出来的句子)。"""
    句们 = 切句(q)
    if not 句们:
        return q, []
    问们 = [s for s in 句们 if 是问句(s)]
    if 问们:
        # 只取最后两句问句：他连着追问时，最后那句最像真正要的
        return " ".join(问们[-2:]), 句们
    return max(句们, key=len), 句们


题 = ("你还记不记得，有一阵子我睡着以后你自己偷偷开新会话接着干，后来我把这权力收回来了，"
      "说别背着我换。现在到多少字才提醒我、到哪条线才动手，我记不清了。")

查, 句们 = 切问(题)
print("切出来的句子：")
for s in 句们:
    print("  -", s, "｜问句" if 是问句(s) else "｜叙述")
print("\n拿去检索的：", 查)

for 名, q in (("原句", 题), ("切出来那句", 查)):
    r = 找相关.search(q, k=5)
    头 = [(s.get("anchor"), round(float(s.get("rank") or 0), 3)) for s in (r.get("segs") or [])[:3]]
    print("\n[%s] route=%s 段=%d" % (名, r.get("route"), len(r.get("segs") or [])))
    for a, s in 头:
        print("   ", a, s)
