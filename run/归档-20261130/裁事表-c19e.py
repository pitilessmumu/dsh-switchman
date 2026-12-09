import sys, io, shutil, os, datetime
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

p = r".dsh-switchman\sandbox-v3\origin\topics.md"
备 = r".dsh-switchman\backups\topics-20261130-1559.md"
shutil.copy2(p, 备)
文 = io.open(p, encoding="utf-8").read()
旧 = "c19e910e-075-c19e910e-082"
新 = "c19e910e-075-c19e910e-078"
n = 文.count(旧)
文 = 文.replace(旧, 新)
io.open(p, "w", encoding="utf-8", newline="\n").write(文)
print("备份：%s" % 备)
print("把 %d 处 75-082 改成 75-078（语料只有 78 段）" % n)
print("改后还剩 082 的：", 文.count("082"))
