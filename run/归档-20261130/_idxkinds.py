import sqlite3, collections
db = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\sandbox-v3\index\v3.db"
c = sqlite3.connect(db)
print("segments 按 kind：")
for k, n in c.execute("select kind, count(*) from segments group by kind order by count(*) desc"):
    print("  %-8s %d" % (k or "(空)", n))
print("segments 按 sid（前 12）：")
for k, n in c.execute("select sid, count(*) from segments group by sid order by count(*) desc limit 12"):
    print("  %-14s %d" % (k, n))
print("axis_rows:", c.execute("select count(*) from axis_rows").fetchone()[0])
