import sys, os, sqlite3
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 路径
db = sqlite3.connect(str(路径.库v3()))
rows = db.execute("select anchor, page_key, substr(text,1,140) from segments where text like '%电池%' order by page_key").fetchall()
print("含「电池」的段：%d" % len(rows))
for a, p, t in rows[:14]:
    print("  %s %s" % (a, (t or "").replace(chr(10), " / ")[:110]))
