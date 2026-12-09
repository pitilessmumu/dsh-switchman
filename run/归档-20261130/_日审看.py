# -*- coding: utf-8 -*-
"""日审：把三根针的坐标、格名、描述摆出来（只读，不改柜）。"""
import json
import sys
from pathlib import Path

sys.path[:0] = [r'.dsh-switchman\v3\run', r'.dsh-switchman\v3\run\模块', r'.dsh-switchman\v3']
from 共用.册 import 抽屉

柜 = json.loads(Path(抽屉.柜路径()).read_text(encoding='utf-8'))
架 = 柜['架']
print('架 2 的键：%s' % list(架['2'])[:10])
print('架 2 样例：%s' % json.dumps(架['2'], ensure_ascii=False)[:300])
格们 = 柜['格']
print('\n格 共 %d 条，样例 %s' % (len(格们), json.dumps(格们[0], ensure_ascii=False)[:220]))
针们 = 柜['针']
print('针 共 %d 条，样例 %s' % (len(针们), json.dumps(针们[0], ensure_ascii=False)[:260]))

要看 = {('2', '10'), ('2', '11'), ('2', '17'), ('2', '19')}
print('\n=== 四格 ===')
for g in 格们:
    if (str(g.get('x')), str(g.get('y'))) in 要看:
        print('%s.%s 名=%s 说法=%s' % (g.get('x'), g.get('y'), g.get('名'), str(g.get('说法'))[:40]))

三段 = ('02.57-03.07', '03.07-04.16', '04.16-04.41')
print('\n=== 三段的针 ===')
for p in 针们:
    if str(p.get('段')) in 三段:
        print('%s | %s.%s | 轮=%s | %s' % (p.get('段'), p.get('x'), p.get('y'),
                                           p.get('轮'), str(p.get('描述'))[:110]))
