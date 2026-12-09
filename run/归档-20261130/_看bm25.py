import sys, os, inspect
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 切词
for n in ("bm25", "query_plan", "terms", "wordset", "tvec"):
    f = getattr(切词, n)
    print(n, inspect.signature(f))
    d = (inspect.getdoc(f) or "").splitlines()
    print("   ", (d[0] if d else "")[:100])
