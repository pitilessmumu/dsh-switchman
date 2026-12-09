import sqlite3
db = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\sandbox-v3\index\v3.new.db"
c = sqlite3.connect(db)
for k, n in c.execute("select kind, count(*) from segments where kind in ('决策','规矩','记忆','错题') group by kind"):
    print("%-5s %d" % (k, n))
print("决策 sid:", [r for r in c.execute("select sid, count(*) from segments where sid='ac000014'")])
print("标题抽样:")
for t, in list(c.execute("select text from segments where sid='ac000014' limit 3")):
    print("   ", t.replace("\n"," ")[:90])
