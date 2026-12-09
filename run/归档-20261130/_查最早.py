import sys, os
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 存储
con = 存储.开()
print("最早一条：", con.execute("SELECT time, kind, substr(text,1,60) FROM segments WHERE kind IN ('木木','二夏') ORDER BY time LIMIT 1").fetchone())
print("逐月：", list(con.execute("SELECT substr(time,1,7) m, COUNT(*) FROM segments WHERE kind IN ('木木','二夏') GROUP BY m ORDER BY m")))
print("最早三天的天：", list(con.execute("SELECT DISTINCT substr(time,1,10) d FROM segments WHERE kind IN ('木木','二夏') ORDER BY d LIMIT 5")))
