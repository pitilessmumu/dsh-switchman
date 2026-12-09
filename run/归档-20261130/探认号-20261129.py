import sys, os, json
sys.path.insert(0, r".dsh-switchman\v3"); sys.path.insert(0, r".dsh-switchman\v3\run")
from 共用.册 import 段表
import datetime
TZ = datetime.timezone(datetime.timedelta(hours=8))
def 秒(ms): return datetime.datetime.fromtimestamp(ms/1000, TZ).strftime("%m-%d %H:%M:%S")
for 天 in ("2026-11-27", "2026-11-29"):
    print("==", 天)
    p = os.path.join("记忆", "轴", 天 + ".md")
    print(" 轴文件在:", os.path.exists(p))
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            if l.strip() and l.startswith("- "):
                print("   轴:", l.strip()[:80])
    try:
        行们 = 段表.日志表(天=天)
        print(" 日志表 %d 行" % len(行们))
        for r in 行们[:6]:
            print("   段:", 秒(int(r.get("起") or 0)), "→", 秒(int(r.get("止") or 0)) if r.get("止") else "-",
                  "壳", str(r.get("壳"))[:8], "号", repr(r.get("号")), "源", r.get("源"))
    except Exception as e:
        print(" 日志表炸:", type(e).__name__, str(e)[:200])
