# -*- coding: utf-8 -*-
"""日审：三根针各开五轮窗（上下各两轮），只打印头和坐标，不整页读。"""
import json
import sys
from pathlib import Path

sys.path[:0] = [r'.dsh-switchman\v3\run', r'.dsh-switchman\v3\run\模块', r'.dsh-switchman\v3']
from 共用.册 import 抽屉, 查看

根 = Path('.')
柜 = json.loads(Path(抽屉.柜路径()).read_text(encoding='utf-8'))
格名 = {(str(g['x']), str(g['y'])): g.get('名') for g in 柜['格']}
天 = '2026-11-16'
要 = ['02:57', '03:07', '04:16']

针们 = [p for p in 柜['针'] if p.get('天') == 天 and any(str(p.get('段', '')).startswith(x) for x in 要)]
print('当天这三段的针共 %d 根' % len(针们))

页根 = 根 / '记忆' / 天
for p in 针们:
    段 = str(p.get('段'))
    起点 = 段.split('-')[0]
    目 = [d for d in 页根.iterdir() if d.is_dir() and d.name.startswith(起点.replace(':', '.')[:5])]
    if not 目:
        print('\n[%s] 找不到页目录（起点 %s）——记「核」' % (段, 起点))
        continue
    页 = next(目[0].glob('*-对话.md'), None)
    if not 页:
        print('\n[%s] 页目录里没有对话页' % 段)
        continue
    轮们 = 查看.拼轮(查看.解析页(页))
    锚, 说明 = 查看.找锚(轮们, 段, str(p.get('轮') or ''))
    起, 止 = 查看.取窗口(轮们, 锚)
    格文 = '、'.join('%s.%s %s' % (x, y, 格名.get((str(x), str(y)), '?')) for x, y in (p.get('格') or []))
    print('\n=== %s 针→%s 轮=%s 锚=%s' % (段, 格文, p.get('轮'), 说明))
    for i in range(起, 止):
        r = 轮们[i]
        问 = ' / '.join(b['文本'].replace('\n', ' ')[:60] for b in r['问'])[:110]
        答 = (r['答'][0]['文本'].replace('\n', ' ')[:60] if r['答'] else '（没答）')
        标 = '>>' if i == 锚 else '  '
        print('%s 第%d轮 他：%s' % (标, i + 1, 问))
        print('        夏：%s' % 答)
