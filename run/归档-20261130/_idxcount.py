import sqlite3
db = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\sandbox-v3\index\v3.db"
c = sqlite3.connect(db)
ts = [r[0] for r in c.execute("select name from sqlite_master where type='table' order by name")]
for t in ts:
    try:
        n = c.execute("select count(*) from [%s]" % t).fetchone()[0]
    except Exception as e:
        n = "ERR %s" % e
    print(t, n)
