import sys, os, datetime
sys.path.insert(0, r".dsh-switchman\v3"); sys.path.insert(0, r".dsh-switchman\v3\run")
from 共用.册 import 段表
TZ = datetime.timezone(datetime.timedelta(hours=8))
def 秒(ms): return datetime.datetime.fromtimestamp(int(ms)/1000, TZ).strftime("%m-%d %H:%M:%S")
正 = os.path.join(r".dsh-switchman", "axis", "正本", "轴")
for 天 in ("2026-11-27", "2026-11-29"):
    p = os.path.join(正, 天 + ".md")
    print("==", 天, "正本在:", os.path.exists(p))
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            if l.startswith("- "):
                print("   正本行:", l.rstrip()[:70])
    try:
        轴行们 = 段表._轴详(天)
        print("   _轴详 %d 行" % len(轴行们))
        for r in 轴行们[:4]:
            print("     ", {k: (str(v)[:40]) for k, v in r.items() if k in ("号","起","止","壳","会话","秒")})
    except Exception as e:
        print("   _轴详炸:", type(e).__name__, str(e)[:120])
    try:
        界 = [b for b in 段表.界们("3954db17")]
        print("   界们 %d 条，末4：" % len(界))
        for b in 界[-4:]:
            print("     ", b.get("源"), 秒(b.get("起") or 0), "→", 秒(b.get("止") or 0) if b.get("止") else "-")
    except Exception as e:
        print("   界们炸:", type(e).__name__, str(e)[:120])
