# -*- coding: utf-8 -*-
import sys, pathlib, tempfile
sys.path.insert(0, r'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run')
from 共用.册 import 切词

真路 = 切词.词表路径()
新 = ['段号索引', '壳日志', '切页']
串 = ['外壳日志','内壳日志','新壳日志','主壳日志','子壳日志','出壳日志',
      '段号索引','时间轴段号索引','号索引','段号','索引',
      '切页','一切页面','切换页面','切开页面','已切页','页面','书页',
      '压缩切口','压缩交接','原文页','页头','壳号','换壳']

旧 = {t: 切词.terms(t) for t in 串}          # 先按真词表建树

tmp = pathlib.Path(tempfile.gettempdir()) / '_词表-255.txt'
行 = [x for x in 真路.read_text(encoding='utf-8').splitlines() if x.strip()]
tmp.write_text('\n'.join(行 + 新) + '\n', encoding='utf-8')
切词.词表路径 = lambda: tmp
切词._TRIE = None
切词._WORDSET = None
变 = 0
for t in 串:
    a, b = 旧[t], 切词.terms(t)
    if a != b:
        变 += 1
        print('%-12s 旧:%-16s 新:%s' % (t, '/'.join(a) or '(空)', '/'.join(b) or '(空)'))
print('变化 %d / %d；词表 %d -> %d' % (变, len(串), len(行), len(行) + 3))
