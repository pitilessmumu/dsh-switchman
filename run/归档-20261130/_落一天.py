# -*- coding: utf-8 -*-
"""把 .dsh-switchman\\轴-重做\\<天>-新轴.md 整份落成正本，再刷视图。

用法：python _落一天.py 2026-11-17 [--干跑]
做的事：
  1. 读草稿；行首 `- 号 ` 后面若没有 `HH:MM:SS-HH:MM:SS [壳]`，按段表补上（起止只从段表取）。
  2. 第一个带字母号的轴行之前的内容算头部：标题、一句说明、以及若干「不挂号的接入行」
     （比如 11-04 开头接住 11-02 M 的那一行——它没有当天段号，不能冒充一个段，否则轴里同号两行）。
  3. 备份老正本 → 写正本（LF、UTF-8）→ 刷视图 → 打印两边 sha1。
"""
import sys, re, shutil, hashlib, pathlib

W = pathlib.Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
sys.path.insert(0, str(W / ".dsh-switchman" / "v3" / "run"))
from 共用.册 import 段表  # noqa: E402

天 = sys.argv[1]
干跑 = "--干跑" in sys.argv[2:]
draft = W / ".dsh-switchman" / "轴-重做" / f"{天}-新轴.md"
zb = W / ".dsh-switchman" / "axis" / "正本" / "轴" / f"{天}.md"
视图 = W / "记忆" / "轴" / f"{天}.md"

if not draft.exists():
    print(f"缺草稿：{draft}")
    sys.exit(2)

rows = {r["号"]: r for r in 段表.表(天=天) if r.get("算段数")}
旧 = draft.read_text(encoding="utf-8-sig").replace("\r\n", "\n").splitlines()
_RE = re.compile(r"^- ([A-Za-z]{1,2})[ \t]+")
_TIME = re.compile(r"^\d\d:\d\d:\d\d-\d\d:\d\d:\d\d\s+\[\w{8}\]\s+")

头, 出, 接入 = [], [], []
过首行 = False
for ln in 旧:
    if not 过首行 and not _RE.match(ln):
        头.append(ln)
        continue
    过首行 = True
    m = _RE.match(ln)
    if not m:
        出.append("!! 认不出段号：" + ln[:40])
        continue
    号 = m.group(1)
    if 号 not in rows:
        出.append(f"!! 段表里没有 {号} 这一段：" + ln[:40])
        continue
    余 = ln[m.end():]
    r = rows[号]
    甲 = f"- {号} {r['起字'][-8:]}-{r['止字'][-8:]} [{r['壳'][:8]}] "
    出.append(甲 + (_TIME.sub("", 余) if _TIME.match(余) else 余))

# 头部：标题 + 一句说明 + 其余（含不挂号的接入行）
title = next((x for x in 头 if x.startswith("# ")), f"# 轴 · {天}")
散 = [x for x in 头 if x.strip() and not x.startswith("#")]
说明 = 散[0].strip() if 散 else ""
接入 = 散[1:]
if not 说明:
    说明 = f"{len(rows)} 段（2026-11-18 按段表重排：号按天从 A 起，起止都从段表取）。"

已写 = [re.match(r"^- (\w+)", x).group(1) for x in 出 if re.match(r"^- (\w+)", x)]
缺 = [k for k in rows if k not in 已写]
正文 = "\n".join([title, "", 说明, ""] + (接入 + [""] if 接入 else []) + 出) + "\n"

print(f"{天}：轴行 {len(已写)}，段表 {len(rows)} 段；接入行 {len(接入)}；缺 {缺 if 缺 else '无'}")
if 干跑:
    print("（干跑，不落盘）")
    for x in 出[:2]:
        print("  " + x[:110])
    sys.exit(0)
if 缺 or len(已写) != len(rows):
    print("行数对不上，不落盘")
    sys.exit(3)

from datetime import datetime  # noqa: E402
戳 = datetime.now().strftime("%Y%m%d-%H%M")
bk = W / ".dsh-switchman" / "backups" / f"正本-{天}-重排前-{戳}.md"
if zb.exists() and not bk.exists():
    bk.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(zb, bk)
    print("备份：", bk.name, bk.stat().st_size, "B")

zb.parent.mkdir(parents=True, exist_ok=True)
zb.write_text(正文, encoding="utf-8", newline="\n")
print("正本：", zb.stat().st_size, "B", len(正文.splitlines()), "行")

from importlib import import_module  # noqa: E402
m = import_module("模块.写轴.内部.轴模块")
r = m.刷视图(str(W), "AX-LAND-001")
print("刷视图：", "ok" if r else r)
for p in (zb, 视图):
    print(p.name, p.stat().st_size, "B", hashlib.sha1(p.read_bytes()).hexdigest()[:12])
