import os, shutil, sys, time
ws = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(ws, ".dsh-switchman", "v3"))
from run.共用.册 import 重建索引, 路径

新库, 新向量 = 路径.临时库(), 路径.临时向量()
库, 向量 = 路径.库v3(), 路径.向量()
for p in (新库, 新向量):
    assert p.is_file(), "缺: %s" % p
    assert p.stat().st_size > 1_000_000, "太小: %s %d" % (p, p.stat().st_size)
print("新库 %.1f MB / 新向量 %.1f MB" % (新库.stat().st_size/1048576, 新向量.stat().st_size/1048576))

标签 = time.strftime("%Y%m%d-%H%M%S")
for 旧 in (库, 向量):
    if 旧.is_file():
        bak = 旧.with_name(旧.name + ".bak-" + 标签)
        shutil.copy2(旧, bak)
        print("备份", bak.name, "%.1f MB" % (bak.stat().st_size/1048576))

os.replace(新库, 库)
os.replace(新向量, 向量)
print("换名完了")
print("戳:", 重建索引._写戳())
print("数:", 重建索引._数(库))
