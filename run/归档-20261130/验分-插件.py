import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 找相关

for q in ("记忆插件是怎么检索的", "插件注入的记忆块是从哪儿来的"):
    r = 找相关._search_impl(q)
    segs = r.get("segs") or []
    print("=== %s（%s 路，%d 段）" % (q, r.get("route"), len(segs)))
    for s in segs[:5]:
        print("  %.3f %s %-4s %s | %s" % (
            float(s.get("score") or 0), s.get("anchor"), (s.get("kind") or "")[:4],
            (s.get("day") or "")[:10],
            (s.get("text") or "").replace("\n", " ")[:62]))
    print()
