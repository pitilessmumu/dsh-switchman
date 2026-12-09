# -*- coding: utf-8 -*-
import sqlite3
c = sqlite3.connect(r'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\sandbox-v3\index\v3.db')
for w in ['切页','压缩交接','钩子','页']:
    r = c.execute('select term,df,idf from terms where term=?', (w,)).fetchone()
    print('%-6s -> %s' % (w, r))
print('terms 总词数', c.execute('select count(*) from terms').fetchone()[0])
