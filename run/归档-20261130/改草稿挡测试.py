# coding: utf-8
"""_草稿挡 现在回四样（多了黄档警报），把它那几条单测的解包跟着改。"""
import io
import sys

sys.stdout.reconfigure(encoding="utf-8")

p = ".dsh-switchman\\v3\\run\\共用\\册\\测试_页领号.py"
s = io.open(p, encoding="utf-8").read()

改 = [
    ('页._草稿挡(草日, _草头(9), 会话, 草根), (True, "A", ""))',
     '页._草稿挡(草日, _草头(9), 会话, 草根)[:2], (True, "A"))'),
    ('页._草稿挡(草日, _草头(15), 会话, 草根), (False, "", ""))',
     '页._草稿挡(草日, _草头(15), 会话, 草根)[:3], (False, "", ""))'),
    ('页._草稿挡(草日, _草头(9), "bbbbbbbb", 草根), (False, "", ""))',
     '页._草稿挡(草日, _草头(9), "bbbbbbbb", 草根)[:3], (False, "", ""))'),
]
for 旧, 新 in 改:
    if s.count(旧) != 1:
        raise SystemExit("对不上：%r 出现 %d 次" % (旧[:40], s.count(旧)))
    s = s.replace(旧, 新)
io.open(p, "w", encoding="utf-8", newline="").write(s)
print("改好三条")
