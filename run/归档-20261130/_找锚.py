# -*- coding: utf-8 -*-
"""给考卷每题找原话锚点：按关键词在库里捞段，列出候选（anchor/时间/切口）。"""
import sys, os, sqlite3
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
from 共用.册 import 存储

DB = 存储.库路()
db = sqlite3.connect(str(DB))
db.row_factory = sqlite3.Row
print("库：%s" % DB)
try:
    print("列：%s" % [r[1] for r in db.execute("PRAGMA table_info(segments)")])
    print("段数：%d" % db.execute("SELECT COUNT(*) FROM segments").fetchone()[0])
except Exception as e:
    print("表看不了：%s" % e)

KEYS = [
    ("钩子收不到", ["UIPI", "icacls", "完整性"]),
    ("zstd 多帧", ["多帧", "zstd"]),
    ("桥停摆", ["停摆"]),
    ("硬链接", ["硬链接"]),
    ("闪黑窗", ["命令提示窗口", "一闪而过"]),
    ("stdout 泄漏", ["stdout"]),
    ("回归考卷", ["考卷"]),
    ("记忆分层", ["常设", "接力"]),
    ("换壳叫人", ["叫他"]),
    ("电池", ["电池"]),
    ("回退兜底", ["兜底"]),
    ("SQLite", ["SQLite"]),
    ("重启带对象", ["对象"]),
    ("轮子", ["轮子"]),
]
for name, kws in KEYS:
    print("\n===== %s =====" % name)
    for kw in kws:
        rows = db.execute(
            "SELECT anchor, kind, time, substr(text,1,90) t FROM segments WHERE text LIKE ? "
            "ORDER BY time DESC LIMIT 4", ("%" + kw + "%",)).fetchall()
        for r in rows:
            print("  [%s] %s %s %s | %s" % (kw, r["anchor"], r["kind"], r["time"],
                                            (r["t"] or "").replace("\n", " ")))
db.close()
