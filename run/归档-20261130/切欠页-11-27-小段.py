import sys, datetime
sys.path.insert(0, r".dsh-switchman\tools")
TZ = datetime.timezone(datetime.timedelta(hours=8))
def ms(s):
    return int(datetime.datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=TZ).timestamp() * 1000)
import 压迹
r = 压迹.切页("3954db17", ms("2026-11-27 20:24:35"), ms("2026-11-27 22:03:56"))
print("切页返回", r)
