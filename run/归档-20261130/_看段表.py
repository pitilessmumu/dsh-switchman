# 看段表长什么样：列名、page_key 形状、几条样
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 共用.册 import 存储

db = 存储.connect()
try:
    列 = [r[1] for r in db.execute("PRAGMA table_info(segments)")]
    print("列：", 列)
    print("段数：", db.execute("SELECT COUNT(*) FROM segments").fetchone()[0])
    for r in db.execute("SELECT anchor, page_key FROM segments ORDER BY anchor LIMIT 3"):
        print("样：", r[0], "|", r[1])
    for r in db.execute("SELECT anchor, page_key FROM segments WHERE page_key LIKE '2026-11-14%' ORDER BY anchor LIMIT 5"):
        print("11-14：", r[0], "|", r[1])
finally:
    db.close()
