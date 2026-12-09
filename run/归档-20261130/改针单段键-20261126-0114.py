# -*- coding: utf-8 -*-
"""把针单最后一行的段键从 11-26/00:01 改到 11-25/12:14（段界更正后）。只改这一行，备份另做。"""
import io
import json

p = r'.dsh-switchman\sandbox-v3\state\针单.jsonl'
行们 = io.open(p, encoding='utf-8').read().splitlines()
旧 = json.loads(行们[-1])
assert 旧.get("段") == "00:01" and 旧.get("天") == "2026-11-26", 旧
新 = {"天": "2026-11-25", "段": "12:14", "格们": ["2.11"], "名": "", "说法": "", "轮": None,
      "写于": "2026-11-26 01:14:00",
      "注": "原记成 11-26/00:01；段界改过后这一段归 11-25 的 B 段"}
行们[-1] = json.dumps(新, ensure_ascii=False)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(行们) + '\n')
print('换好了，共', len(行们), '行；尾行=', 行们[-1][:120])
