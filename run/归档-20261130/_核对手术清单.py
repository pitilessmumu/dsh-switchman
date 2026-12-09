# 只读核对：给手术清单取证（2026-11-13 05:0x）
import hashlib, os, sys
from pathlib import Path

WS = Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
SW = WS / ".dsh-switchman"
B = Path(r"E:\家里备份\backups")

def sh(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()[:12]

def lines(p):
    try:
        return sum(1 for _ in open(p, encoding="utf-8", errors="replace"))
    except Exception as e:
        return -1

pairs = [
    (B/r"切段下沉-20261113-034742\页.py.bak", SW/r"v3\run\共用\册\页.py"),
    (B/r"读轴进册-20261113-0418\册\轴.py", SW/r"v3\run\共用\册\轴.py"),
    (B/r"读轴进册-20261113-0418\册\页.py", SW/r"v3\run\共用\册\页.py"),
    (B/r"跨零点-20261113-0439\页.py", SW/r"v3\run\共用\册\页.py"),
    (B/r"跨零点-20261113-0439\轴.py", SW/r"v3\run\共用\册\轴.py"),
    (B/r"轴段数-20261113-0452\2026-11-05.md.bak", SW/r"axis\正本\轴\2026-11-05.md"),
    (B/r"轴段数-20261113-0452\2026-11-07.md.bak", SW/r"axis\正本\轴\2026-11-07.md"),
    (B/r"咀嚼-20261113-0336\找相关.py", SW/r"v3\run\共用\册\找相关.py"),
    (B/r"咀嚼-20261113-0336\时间片.py", SW/r"v3\run\共用\册\时间片.py"),
    (B/r"咀嚼-20261113-0336\定位.py", SW/r"v3\run\共用\册\定位.py"),
    (B/r"进门闸-20261113-0403\run\共用\册\页.py", SW/r"v3\run\共用\册\页.py"),
    (B/r"进门闸-20261113-0403\run\共用\册\路径.py", SW/r"v3\run\共用\册\路径.py"),
    (B/r"咀嚼-20261113-0336\main.py", SW/r"v3\run\main\main.py"),
]
print("== 备份 vs 现在 ==")
for a, b in pairs:
    if a.exists() and b.exists():
        print("%-46s %-30s %s 行 %s->%s" % (a.relative_to(B), b.relative_to(WS), "DIFF" if sh(a) != sh(b) else "SAME", lines(a), lines(b)))
    else:
        print("缺: %s | %s" % (a, b))

print("\n== mem-to-corpus 两份 ==")
for p in [SW/r"run\mem-to-corpus.py", SW/r"v3\旧\run\mem-to-corpus.py",
          SW/r"backups\WB-回退前快照-20261112-0443\②新体系-0343\mem-to-corpus.py",
          SW/r"backups\加号前-20261112-0550\mem-to-corpus.py"]:
    if p.exists():
        head = [l.rstrip() for l in open(p, encoding="utf-8", errors="replace") if l.startswith(("WS =", "MEM =", "STATE"))][:4]
        import datetime
        mt = datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime("%m-%d %H:%M")
        print(mt, p.name, p.parent.name, "|", " ; ".join(head))

print("\n== 轴镜像 vs 正本 ==")
for day in ["2026-11-05", "2026-11-07"]:
    a = SW/r"axis\正本\轴"/(day+".md")
    b = WS/r"记忆\轴"/(day+".md")
    print(day, "正本", sh(a), "镜像", sh(b) if b.exists() else "-", "SAME" if b.exists() and sh(a) == sh(b) else "DIFF")

print("\n== 记忆目录 ==")
for d in sorted([x for x in (WS/"记忆").iterdir() if x.is_dir() and x.name.startswith("2026-")]):
    n = len([y for y in d.iterdir() if y.is_dir()])
    import datetime
    print(d.name, "页目录", n, datetime.datetime.fromtimestamp(d.stat().st_mtime).strftime("%m-%d %H:%M"))
old = WS/r"记忆\_旧段"
print("旧段 页目录", len([y for y in old.iterdir() if y.is_dir()]), "文件", len(list(old.rglob("*.*"))))

print("\n== 备份目录（11-12 起）==")
import datetime
for root in [B, SW/"backups"]:
    for d in sorted([x for x in root.iterdir() if x.is_dir()]):
        mt = d.stat().st_mtime
        if mt > datetime.datetime(2026, 11, 11, 20, 0).timestamp():
            n = len(list(d.rglob("*.*")))
            print(datetime.datetime.fromtimestamp(mt).strftime("%m-%d %H:%M"), n, d)
