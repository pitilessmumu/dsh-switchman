import sys, io, os, collections
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 查看, 轮次, 段表

根 = os.path.join(os.getcwd(), "记忆")

print("=== _找页 11-27 / 11-29 逐步 ===")
for 天, 段 in (("2026-11-27", "00:00-20:22"), ("2026-11-29", "00:15-00:46")):
    起, 止 = 轮次.段窗(段)
    p = 轮次._找页(os.path.join(根, 天), 起, 止)
    print(天, 段, "起", 起, "止", 止, "→", p)
    行, 据 = 段表.定位(天, "%02d:%02d" % (起[0], 起[1]), 页根=根)
    print("   定位:", 据, (行 or {}).get("目录"), "天=", (行 or {}).get("天"),
          "起字=", (行 or {}).get("起字"), "止字=", (行 or {}).get("止字"))
    止日 = 天 if 止 > 起 else 查看._加一天(天)
    print("   段止日:", 止日, "止字[:10]=", (行 or {}).get("止字", "")[:10],
          "止比较:", (行 or {}).get("止字", "")[11:19], ">= %02d:%02d:%02d" % 止)

print("=== 43 小时那页每块「日」的分布 ===")
p = os.path.join(根, "2026-11-26", "01.05-20.24", "01.05-20.24-对话.md")
块 = 查看.补日(查看.解析页(p), 查看.页头日(p))
c = collections.Counter(b.get("日") for b in 块)
print(" 页头日:", 查看.页头日(p), "块数:", len(块))
for 日, n in sorted(c.items()):
    print("  ", 日, n)
倒 = 0
上 = None
for b in 块:
    t = 查看.时刻(b)
    if 上 is not None and t < 上:
        倒 += 1
        if 倒 <= 5:
            print("   回卷:", 上, "→", t)
    上 = t
print(" 时刻倒退次数:", 倒)
