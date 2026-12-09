import io

p = r".dsh-switchman\v3\run\模块\写轴\__init__.py"
t = io.open(p, encoding="utf-8").read()
对 = [
    ("out[中文] = clean(v)", "out[中文] = _clean(v)"),
    ("def clean(文):", "def _clean(文):"),
    ('v = clean("" if 值 is None else str(值))', 'v = _clean("" if 值 is None else str(值))'),
]
for 旧, 新 in 对:
    if 旧 not in t:
        print("没找到：", 旧[:40])
    t = t.replace(旧, 新)
io.open(p, "w", encoding="utf-8", newline="\n").write(t)
import re
余 = re.findall(r"(?<!_)clean\(", t)
print("改完还剩裸 clean( 调用 %d 处" % len(余))
