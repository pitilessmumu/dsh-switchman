# 11-15 下午两点五十到三点那段：换一个页看一眼（判针那天晚上 487 根）
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 共用.册 import 存储

db = 存储.connect()
try:
    rows = db.execute(
        "SELECT anchor, page_key, substr(text,1,120) FROM segments "
        "WHERE page_key LIKE '2026-11-15%' AND page_key LIKE '%14:5%' ORDER BY anchor LIMIT 12"
    ).fetchall()
    for a, p, t in rows:
        print(a, "|", p, "|", t.replace("\n", " "))
    print("---- 夜里判针那段(21:54 之类) ----")
    for a, p, t in db.execute(
        "SELECT anchor, page_key, substr(text,1,100) FROM segments "
        "WHERE page_key LIKE '2026-11-15%' AND (page_key LIKE '%15:%' OR page_key LIKE '%16:%') "
        "AND (text LIKE '%487%' OR text LIKE '%判针%' OR text LIKE '%十一天%') LIMIT 8"):
        print(a, "|", p, "|", t.replace("\n", " "))
finally:
    db.close()
