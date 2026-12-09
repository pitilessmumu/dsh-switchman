import os
正 = os.path.join(r".dsh-switchman", "axis", "正本", "轴")
for 天 in ("2026-11-26","2026-11-27","2026-11-28","2026-11-29"):
    p = os.path.join(正, 天 + ".md")
    print("==", 天)
    if not os.path.exists(p):
        print("   没这个文件"); continue
    for l in open(p, encoding="utf-8"):
        if l.startswith("- "):
            print("   ", l[2:40])
