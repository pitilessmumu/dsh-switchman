# -*- coding: utf-8 -*-
"""改日审.json 里我刚写的那一条「晃抽屉」措辞：原来把「54 格」当成「54 格平不了」。

只改最后一条记录的 `晃` 一个字段，别的一个字不动；改前留底。
"""
import io
import json
import shutil

p = r'.dsh-switchman/sandbox-v3/state/日审.json'
shutil.copyfile(p, p + '.20261126-2202.改晃措辞前.bak')
日 = json.load(io.open(p, encoding='utf-8'))
末 = 日['记录'][-1]
assert 末.get('何时', '').startswith('2026-11-26T22:01'), 末.get('何时')
assert '54 格' in 末.get('晃', ''), 末.get('晃')
末['晃'] = ('柜里 716 根针，该有 781 个标签，盘上 780 个；缺 1、多 0、坏 0、缺轮 1 处。'
           '按格数另有 9 格差（1.1 缺 7、1.4 缺 20、1.5 缺 5、1.6 缺 8、1.7 缺 8、1.8 缺 3、'
           '1.9 缺 18、1.10 缺 5、2.11 缺 1）——那套是把 V2／V3 子目录分开数的，跟总数那套'
           '口径不同，两套对不上，记核不硬判。')
io.open(p, 'w', encoding='utf-8', newline='').write(json.dumps(日, ensure_ascii=False, indent=1))
print('改好了，末条何时', 末['何时'])
