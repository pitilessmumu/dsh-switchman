# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, r'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run')
from 共用.册 import 找相关
r = 找相关.search('切页')
段 = getattr(r, 'segs', None) or getattr(r, 'segs_all', None) or []
print('route=', getattr(r, 'route', None), '段数=', len(段))
for s in 段[:3]:
    t = (s.get('text') or '')[:60].replace('\n', ' ')
    print(' ', s.get('id') or s.get('段'), '|', t)
