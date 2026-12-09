# -*- coding: utf-8 -*-
import sys, sqlite3
sys.path.insert(0, r'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run')
db = r'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\sandbox-v3\index\v3.db'
c = sqlite3.connect(db)
词 = dict(c.execute('select k,v from meta').fetchall())
for k in ['tokenizer','vocab_hash','vocab_n','keep_single','built_at','tokenizer_rev']:
    if k in 词:
        print('%-14s %s' % (k, 词[k]))
from 共用.册 import 索引新旧
print('索引新旧：', 索引新旧.stale())
