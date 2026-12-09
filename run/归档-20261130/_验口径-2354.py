import sys, io
sys.path.insert(0, r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3")
sys.stdout.reconfigure(encoding="utf-8")
import freshness
print("口径串:", repr(freshness._now_vocab()))
print("词表:", freshness.WORDLIST)
import db
print("db.HIT_FLOOR:", db.corpus_name if hasattr(db,"corpus_name") else "n/a")
