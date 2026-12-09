import sys, datetime
sys.path.insert(0, r".dsh-switchman\v3"); sys.path.insert(0, r".dsh-switchman\v3\run")
import io, contextlib
from 共用.册 import 段表
TZ = datetime.timezone(datetime.timedelta(hours=8))
def 秒(ms):
    return datetime.datetime.fromtimestamp(int(ms)/1000, TZ).strftime("%m-%d %H:%M:%S") if ms else "-"
段表._不读轴 = True
for 天 in ("2026-11-26","2026-11-27","2026-11-28","2026-11-29"):
    流 = io.StringIO()
    try:
        with contextlib.redirect_stdout(流):
            行们 = 段表.日志表(天=天)
        print("==", 天, len(行们), "行")
        for r in 行们:
            print("   ", 秒(r.get("起")), "→", 秒(r.get("止")), "壳", str(r.get("壳"))[:8],
                  "源", r.get("起源"), "→", r.get("止源"), "真末", 秒(r.get("真末")))
    except Exception as e:
        print("==", 天, "炸:", type(e).__name__, str(e)[:150])
