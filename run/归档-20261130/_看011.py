import sys, os, inspect
sys.path[:0] = [os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run")]
sys.stdout.reconfigure(encoding="utf-8")
from 共用.册 import 切词, 存储
print(inspect.signature(切词.idf_of))
print(inspect.signature(切词.is_func_word))
t = 存储.开().execute("SELECT text FROM segments WHERE anchor='ac000005-011'").fetchone()[0]
print("---- ac000005-011 全文 ----")
for ln in t.splitlines():
    print(" |", ln[:110])
