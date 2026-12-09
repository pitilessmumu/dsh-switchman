import sys
sys.path.insert(0, r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3")
from run.共用.册 import 切词, 路径
for n in ("vocab_version", "keep_single", "KEEP_SINGLE", "TOKENIZER_REV", "词表路径"):
    print("%-14s %s" % (n, hasattr(切词, n)))
print("now_vocab:", "%s:%d:%d" % (切词.vocab_version(), 切词.keep_single(), 切词.TOKENIZER_REV))
print("根:", 路径.根())
print("记忆:", 路径.记忆())
print("库v3:", 路径.库v3())
print("索引v3:", 路径.索引v3())
print("沙箱:", 路径.沙箱())
