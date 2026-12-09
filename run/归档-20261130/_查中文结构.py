import sys, os, sqlite3, time
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 路径, 找相关
db = sqlite3.connect(str(路径.库v3()))
rows = db.execute("select anchor, page_key, substr(text,1,90) from segments where text like '%中文结构%'").fetchall()
print("库里含「中文结构」的段：%d" % len(rows))
for a, p, t in rows[:6]:
    print("  %s %s %s" % (a, p, (t or "").replace(chr(10), " / ")[:70]))
t0 = time.time()
r = 找相关.search("中文结构", k=8) or {}
print("检索 route=%s %.0fs" % (r.get("route"), time.time()-t0))
for s in (r.get("segs") or [])[:8]:
    a = s.get("anchor")
    print("  %-16s %s" % (a, (s.get("text") or "").replace(chr(10), " / ")[:70]))
