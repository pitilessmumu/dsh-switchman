import sys, os, sqlite3
sys.path.insert(0, os.path.join(".dsh-switchman", "v3", "run"))
from 共用.册 import 路径
db = sqlite3.connect(str(路径.库v3()))
for 词 in ("桌宠", "挂件融合", "桌面宠物"):
    rows = db.execute("select anchor, page_key, substr(text,1,90) from segments where text like ? order by page_key", ("%" + 词 + "%",)).fetchall()
    print("【%s】%d 段" % (词, len(rows)))
    for a, p, t in rows[:4]:
        print("  %s %s %s" % (a, p, (t or "").replace(chr(10), " / ")[:80]))
