# 补找：针落在某个时间窗里的那一段（页窗要盖住针的时刻，判针才认得上）
import sys, os, io, re

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))
from 共用.册 import 存储


def 分(s):
    m = re.match(r"(\d{1,2}):(\d{2})", s or "")
    return int(m.group(1)) * 60 + int(m.group(2)) if m else None


# (编号, 日期, 针起, 针止, [关键词])
问 = [
    ("通1", "2026-11-01", "20:30", "20:30", ["换壳", "140k", "水位", "收回来"]),
    ("通2", "2026-11-01", "20:29", "20:29", ["pythonw", "黑窗", "子进程", "CREATE_NO_WINDOW"]),
    ("通5", "2026-11-07", "04:19", "05:15", ["Qwen3", "8B", "本地模型", "显存"]),
    ("通6", "2026-11-01", "21:00", "21:00", ["铁律", "停手", "探活", "低沉"]),
    ("通8", "2026-11-15", "04:22", "04:40", ["探测仪", "四样", "账", "页"]),
    ("通15", "2026-11-04", "22:09", "23:08", ["喊", "名字", "交回去", "说话方式"]),
    ("轴5", "2026-11-16", "08:16", "08:36", ["工具柜", "改名", "充电", "量具"]),
    ("轴7", "2026-11-15", "14:54", "15:03", ["487", "针", "判", "柜"]),
]

db = 存储.connect()
out = io.StringIO()
try:
    for 号, 天, 起, 止, 词们 in 问:
        s1, s2 = 分(起), 分(止)
        rows = db.execute(
            "SELECT anchor, page_key FROM segments WHERE page_key LIKE ?", (天 + "%",)).fetchall()
        中 = []
        for a, p in rows:
            窗 = p.split("|")[2]
            x, _, y = 窗.partition("-")
            x, y = 分(x), 分(y or x)
            if x is None or y is None:
                continue
            if x <= s2 and y >= s1:
                中.append((a, p))
        out.write("\n=== %s %s %s-%s 窗里有 %d 段\n" % (号, 天, 起, 止, len(中)))
        for a, p in 中:
            t = db.execute("SELECT text FROM segments WHERE anchor=?", (a,)).fetchone()[0] or ""
            t1 = t.replace("\n", " ")
            击 = [w for w in 词们 if w in t1]
            if 击:
                i = min(t1.find(w) for w in 击)
                out.write("   %-14s %s  %s  … %s\n"
                          % (a, p, ",".join(击), t1[max(0, i - 40):i + 70]))
        if not any(True for a, p in 中):
            out.write("   （窗里没有段）\n")
finally:
    db.close()

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_WB锚补.txt")
open(p, "w", encoding="utf-8").write(out.getvalue())
print("写到", p, len(out.getvalue()), "字")
