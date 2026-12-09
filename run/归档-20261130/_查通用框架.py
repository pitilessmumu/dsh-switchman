import sys, os, sqlite3
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 路径
db = sqlite3.connect(str(路径.库v3()))
for 词 in ("通用框架", "插线板"):
    rows = db.execute("select anchor, substr(text,1,110) from segments where text like ? order by page_key", ("%" + 词 + "%",)).fetchall()
    print("【%s】%d 段" % (词, len(rows)))
    for a, t in rows[:5]:
        print("  %s %s" % (a, (t or "").replace(chr(10), " / ")[:100]))
