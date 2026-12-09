# -*- coding: utf-8 -*-
"""WB 外审两条修复的实测（第二版）：
  一、库外闸不再拿对话段边界挡轴行（模拟断档期：把 _in_lib 假装成 False）
  二、res["重审"] 有人读：main.py 找相关 的 stdout 里说得出「要什么线索 / 翻要花多少」
"""
import ast
import sys

sys.path[:0] = [r'.dsh-switchman\v3\run', r'.dsh-switchman\v3\run\模块', r'.dsh-switchman\v3']

for p in (r'.dsh-switchman\v3\run\共用\册\时间片.py',
          r'.dsh-switchman\v3\run\共用\册\找相关.py',
          r'.dsh-switchman\v3\run\main\main.py'):
    ast.parse(open(p, encoding='utf-8').read(), p)
print('[语法] 三份都过')

from 共用.册 import 时间片, 找相关, 存储

# ── 一、闸：模拟「对话段没进库、轴上有行」
print('\n[闸] _in_axis: 11-10=%s  11-20=%s  11-05=%s'
      % (时间片._in_axis('2026-11-10'), 时间片._in_axis('2026-11-20'),
         时间片._in_axis('2026-11-05')))

真_in_lib = 时间片._in_lib
真_in_axis = 时间片._in_axis
try:
    时间片._in_lib = lambda d: False          # 假装对话段没进库（断档期）
    r = 时间片.piece('11月10号那天干了什么')
    print('[闸] 断档期模拟（对话说没有、轴有行）：route=%s 段=%d axis_lane=%s'
          % (r.get('route') if r else None, len((r or {}).get('segs') or []),
             (r or {}).get('axis_lane')))
    print('     note: %s' % str((r or {}).get('note'))[:110])

    时间片._in_axis = lambda d: False         # 轴也没有 → 该老老实实说库外
    r2 = 时间片.piece('11月10号那天干了什么')
    print('[闸] 两边都没有：route=%s note=%s'
          % ((r2 or {}).get('route'), str((r2 or {}).get('note'))[:70]))
finally:
    时间片._in_lib = 真_in_lib
    时间片._in_axis = 真_in_axis

# ── 二、重审：找一个「三层空手」的真问题，看 res["重审"] 在不在
候选 = ['青花瓷的烧制温度是多少', '鲸鱼睡觉怎么呼吸', '拓扑排序的时间复杂度怎么算',
        '那个东西后来怎么弄的']
用 = None
for q in 候选:
    r = 找相关.search(q)
    重 = r.get('重审') or {}
    print('[重审] %-16s route=%-4s 段=%d 重审=%s'
          % (q, r.get('route'), len(r.get('segs') or []), bool(重)))
    if 重 and not 用:
        用 = (q, 重)

if 用:
    q, 重 = 用
    print('\n[重审] 拿这一问交给 main.py 说话：%s' % q)
    print('    轮=%s' % 重.get('轮', 1))
    print('    话=%s' % 重.get('话'))
else:
    print('\n[重审] 候选里没有一个落在空手分支上——这一栏没验到，如实记')
