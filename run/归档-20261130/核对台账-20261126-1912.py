# -*- coding: utf-8 -*-
"""漏斗台账核对（2026-11-26 19:12）：两份 AlphaGo 条目，按块锚认，不按行号认。"""
import io

p = r'.dsh-switchman\helper\ledger\ledger-2026-10-31.md'
行 = io.open(p, encoding='utf-8').read().splitlines(keepends=True)

块们 = []
for i, l in enumerate(行):
    if l.startswith('## '):
        块们.append([i, len(行)])
for k in range(len(块们) - 1):
    块们[k][1] = 块们[k + 1][0]


def 改(标, 原文尾, 新核):
    for 起, 止 in 块们:
        if 标 not in 行[起]:
            continue
        assert 原文尾 in ''.join(行[起:止]), 标
        位 = [j for j in range(起, 止) if 行[j].startswith('- 核对：')]
        assert len(位) == 1, (标, 位)
        行[位[0]] = 新核
        return 位[0] + 1
    raise AssertionError('找不到块 ' + 标)


甲 = ('- 核对：2026-11-26 19:12 已核（这是核对，回原文对过）——结论大体对（Master 账号 60 连胜、'
      'AlphaZero 21 天到 Master 水平都在原文里），但有一处夸大：关键句「新版 AlphaGo Zero 在 3 天内'
      '超越所有版本」不对——原文是「3 天学习、100:0 超越 AlphaGo Lee，21 天到 Master 水平，40 天才'
      '超过所有之前的版本」；「超越所有」是 40 天，不是 3 天。结论把「21 天到 Master 水平」写成'
      '「达到胜过柯洁的水平」也偏了一点。\n')
乙 = ('- 核对：2026-11-26 19:12 已核（这是核对，回原文对过）——结论等于没说（把「时间线／比分／退役」'
      '罗列一遍又说「确定了影响力」，没有一条可用的硬结论；原文是维基条目，硬事实很多）；'
      '关键句有一处张冠李戴：「分布式计算版本在未让子情况下击败李世石」——分布式版原文只对应'
      '「2015 年 10 月 5:0 胜樊麾」，4:1 胜李世石那场原文没说是分布式版；另两句（谷歌云＋光缆、'
      '新版耗能下降 10000 到 40000 TDP）跟原文一致。\n')

print('21:26:57 → 第', 改('21:26:57', 'orig-2026-10-31T21-26-57.txt', 甲), '行')
print('23:18:46 → 第', 改('23:18:46', 'orig-2026-10-31T23-18-46.txt', 乙), '行')
io.open(p, 'w', encoding='utf-8', newline='').write(''.join(行))
print('写回完成，共', len(行), '行')
