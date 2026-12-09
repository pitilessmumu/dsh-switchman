"""核影子块里的 parent 在 V3 库里还对不对得上（只读）。"""
import json
import sqlite3
from pathlib import Path

WS = Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
J = WS / "memory-lab" / "index" / "shadow.json"
DB = WS / ".dsh-switchman" / "sandbox-v3" / "index" / "v3.db"

items = json.load(open(J, encoding="utf-8"))["items"]
con = sqlite3.connect(str(DB))
con.row_factory = sqlite3.Row
cols = [r[1] for r in con.execute("PRAGMA table_info(segments)")]
print("segments 列：", cols, "| 段数：", con.execute("SELECT count(*) FROM segments").fetchone()[0])

没 = []
有 = 0
for it in items:
    p = it["parent"]
    sid, _, seq = p.rpartition("-")
    row = con.execute("SELECT 1 FROM segments WHERE anchor=?", (p,)).fetchone()
    if row is None:
        sid2, _, n2 = p.rpartition("-")
        row = con.execute("SELECT 1 FROM segments WHERE sid=? AND CAST(n AS TEXT)=?",
                          (sid2, n2)).fetchone()
    if row:
        有 += 1
    else:
        没.append(p)

print("影子块 %d 条；parent 在库里找得到 %d 条，找不到 %d 条" % (len(items), 有, len(没)))
if 没:
    print("找不到的：", "、".join(没[:15]), "…" if len(没) > 15 else "")
