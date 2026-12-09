import io, re
t = io.open(r"记忆\抽屉.md", encoding="utf-8").read()
格们 = re.split(r"\n## ", t)
for g in 格们:
    if "悬浮球" in g[:60] or "挂件" in g:
        头 = g.splitlines()[0][:50]
        命中 = [l for l in g.splitlines() if ("挂件" in l or "鲸鱼" in l or "桌宠" in l or "找我的说法" in l)]
        print("【格】%s" % 头)
        for l in 命中[:6]:
            print("   " + l[:120])
