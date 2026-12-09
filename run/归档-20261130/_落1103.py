# -*- coding: utf-8 -*-
"""整份重写 11-03 正本：A/B/C/D 四行，起止取钟索引的拍，行尾指回 11-02 的 M；然后刷视图。"""
import pathlib, shutil, hashlib, sys, datetime

W = pathlib.Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
zb = W / ".dsh-switchman" / "axis" / "正本" / "轴" / "2026-11-03.md"
bk = W / ".dsh-switchman" / "backups" / "正本-2026-11-03-重排前-20261118-0611.md"

body = """# 轴 · 2026-11-03

段表这一天 0 段（整条会话是一个刀口，没被切），轴上四行按钟索引的拍分簇，号按天从 A 起；正文都不在这一天，在 2026-11-02 的 M 里。

- A 00:05:42-01:57:57 [aef2fa70] 做了什么：错题集从二十七条补到六十三条、`tshoot` 改看覆盖率；派子代理只靠记忆答二十题，十二答上、零编造但条数错；gate-check 的 k 从三改八跑回归。｜聊了什么：聊怎么测记忆，落点是答不出就明说、有出处不等于内容对。｜停在哪：考卷还 18/19，看门狗注记补上井号才过基线。｜这一天在 2026-11-02 的 M 里。
- B 11:33:08-13:27:47 [aef2fa70] 做了什么：查出册节闸门是 0.30、重排只给 0.058；写自述句冲上 19/19，按智谱改成只进排序退回 18/19；把「球」测取回，查到卡在 CAND=20，改 35 后命中但每问五秒变十三秒。｜聊了什么：聊 18/19 该改闸门还是记成已知局限；木木点出另写一份多余。｜停在哪：三个取舍摆给木木定，他要出门，让写成文档去问 WB。｜这一天在 2026-11-02 的 M 里。
- C 16:29:54-18:18:39 [aef2fa70] 做了什么：WB 余额用完判断不等它；为 codex 重打代码包和三句问题；查更新会不会损坏工作文件，备份插件补丁配置和 dsh-runtimes 路径。｜聊了什么：聊银行卡常年不用、进 1.3 万当天转出被封，落点先打客服分清风控还是司法冻结、别找黄牛。｜停在哪：确认本体早更新过、新版能正常对话。｜这一天在 2026-11-02 的 M 里。
- D 23:23:07-23:36:19 [aef2fa70] 做了什么：卡里有钱转不出又没冻结，先判非柜面限制，木木更正成部分冻结五百，改判司法或涉诈；木木说没大米了，定外审全停、定位层关掉、本地 7B 不停。｜聊了什么：聊欠的钱一直拖、妈妈的钱只给看不让用，落点是这两件都推不动。｜停在哪：让木木明天先打客服问清冻结机关。｜这一天在 2026-11-02 的 M 里。
"""

if zb.exists() and not bk.exists():
    bk.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(zb, bk)
    print("备份：", bk.name, bk.stat().st_size, "B")

zb.write_text(body, encoding="utf-8", newline="\n")
print("正本写入：", zb.stat().st_size, "B", len(body.splitlines()), "行")

sys.path.insert(0, str(W / ".dsh-switchman" / "v3" / "run"))
try:
    from importlib import import_module
    m = import_module("模块.写轴.内部.轴模块")
    r = m.刷视图(str(W), "AX-LAND-001")
    print("刷视图：", r)
except Exception as e:
    print("刷视图失败：", type(e).__name__, e)

v = W / "记忆" / "轴" / "2026-11-03.md"
for p in (zb, v):
    if p.exists():
        print(p.name, p.stat().st_size, "B", hashlib.sha1(p.read_bytes()).hexdigest()[:12])
