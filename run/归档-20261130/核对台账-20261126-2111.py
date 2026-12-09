# -*- coding: utf-8 -*-
"""漏斗台账最后一条（01:52:48 RapidOCR）：按块锚认，只改「核对」那一行。"""
import io

p = r'.dsh-switchman\helper\ledger\ledger-2026-11-01.md'
行 = io.open(p, encoding='utf-8').read().splitlines(keepends=True)

块们 = []
for i, l in enumerate(行):
    if l.startswith('## '):
        块们.append([i, len(行)])
for k in range(len(块们) - 1):
    块们[k][1] = 块们[k + 1][0]

for 起, 止 in 块们:
    if '01:52:48' not in 行[起]:
        continue
    assert 'orig-2026-11-01T01-52-48.txt' in ''.join(行[起:止])
    位 = [j for j in range(起, 止) if 行[j].startswith('- 核对：')]
    assert len(位) == 1 and 行[位[0]].strip() == '- 核对：未核对', 位
    行[位[0]] = ('- 核对：2026-11-26 21:11 已核（这是核对，回原文对过）——'
                 '三条结论、三条关键句跟原文一字不差，没有漏、没有读反，也没把「才第一次调用才加载」'
                 '缩成「启动时加载」。唯一小毛刺是结论首行前面多带了一个「- 」，不影响意思。\n')
    io.open(p, 'w', encoding='utf-8', newline='').write(''.join(行))
    print('改好了，位置', 位[0] + 1)
    break
else:
    raise AssertionError('没找到 01:52:48 那一块')
