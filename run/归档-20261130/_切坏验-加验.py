# -*- coding: utf-8 -*-
import sys, pathlib, tempfile
sys.path.insert(0, r'C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run')
from 共用.册 import 切词
真路 = 切词.词表路径()
加 = ['切页', '段号索引']
串 = ['一切','一切页','一切页面','这一切页面上','切页','切页头','页面切换','把切页挪了',
      '段号索引','号索引','索引','段号','时间段号索引','段落索引']
旧 = {t: 切词.terms(t) for t in 串}
tmp = pathlib.Path(tempfile.gettempdir()) / '_词表-254.txt'
行 = [x for x in 真路.read_text(encoding='utf-8').splitlines() if x.strip()]
tmp.write_text('\n'.join(行 + 加) + '\n', encoding='utf-8')
切词.词表路径 = lambda: tmp
切词._TRIE = None; 切词._WORDSET = None
变 = 0
for t in 串:
    a, b = 旧[t], 切词.terms(t)
    if a != b:
        变 += 1
        print('%-14s 旧:%-14s 新:%s' % (t, '/'.join(a) or '(空)', '/'.join(b) or '(空)'))
print('变化 %d / %d' % (变, len(串)))
