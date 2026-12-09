# coding: utf-8
"""把 clause.py 搬进 共用\\册\\切句.py（切词离不开它，同一拍搬完）2026-11-13 00:1x"""
import io
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
V3 = os.path.join(W, ".dsh-switchman", "v3")
册 = os.path.join(V3, "run", "共用", "册")
BK = r"E:\家里备份\backups\v3-搬切词-20261113-0000"
PY = io.open(os.path.join(W, ".dsh-switchman", "memory", "python-path.txt"), encoding="utf-8").read().strip()


def 读(p):
    return io.open(p, encoding="utf-8").read()


def 写(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)


os.makedirs(BK, exist_ok=True)
for p in [os.path.join(V3, "clause.py"), os.path.join(V3, "check-layer1.py"),
          os.path.join(册, "切词.py")]:
    shutil.copy2(p, os.path.join(BK, os.path.basename(p) + ".切句前"))
print("备份 3 份")

旧 = os.path.join(V3, "clause.py")
新 = os.path.join(册, "切句.py")
if os.path.exists(旧):
    shutil.move(旧, 新)
    print("clause.py → 共用\\册\\切句.py")

s = 读(新)
s = s.replace("import config", "from . import 路径  # 罐子里的路径只问这一册")
s = s.replace("config.WS", "路径.根()")
assert "config." not in s, "切句里还留着 config."
写(新, s)

# 切词：改叫切句
p = os.path.join(册, "切词.py")
s = 读(p)
s = s.replace("import clause  # 小句切分 / 四槽 / 时间锚（2026-11-04 新开的一层，只产元数据）",
              "from . import 切句  # 小句切分 / 四槽 / 时间锚（2026-11-04 新开的一层，只产元数据；原 clause.py）")
s = re.sub(r"\bclause\.", "切句.", s)
写(p, s)
print("切词：import 和 4 处调用改成 切句")

# check-layer1
p = os.path.join(V3, "check-layer1.py")
s = 读(p)
s = re.sub(r"(?m)^(\s*)import clause\b", r"\1from run.共用.册 import 切句", s)
s = re.sub(r"\bclause\.", "切句.", s)
s = s.replace("clause.py（小句四槽 + 时间锚）", "切句.py（小句四槽 + 时间锚，原 clause.py）")
写(p, s)
print("check-layer1：改成 切句")

# 共用登记
p = os.path.join(V3, "run", "共用", "__init__.py")
s = 读(p)
if "切句" not in s:
    s = s.replace("from .册 import 路径, 外呼, 钟, 切词", "from .册 import 路径, 外呼, 钟, 切词, 切句")
    s = s.replace('注册.记("切词", 切词.terms, "把一句话切成词（1-gram + 2-gram，词表最长匹配）")',
                  '注册.记("切词", 切词.terms, "把一句话切成词（1-gram + 2-gram，词表最长匹配）")\n'
                  '注册.记("切句", 切句.cut, "一句话切成小句（句末硬断 / 呼语软断 / 时间锚看句首）")')
    写(p, s)
    print("共用登记：加了名字「切句」")

改过 = [新, p, os.path.join(册, "切词.py"), os.path.join(V3, "check-layer1.py")]
坏 = 0
for q in 改过:
    r = subprocess.run([PY, "-m", "py_compile", q], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        坏 += 1
        print("编译失败", os.path.basename(q), r.stderr[-300:])
print("编译：坏 %d" % 坏)

for 命令 in (["清单"],):
    r = subprocess.run([PY, os.path.join(V3, "run", "main", "main.py")] + 命令,
                       capture_output=True, text=True, encoding="utf-8")
    print("main %s 退 %d" % (命令[0], r.returncode))
    print((r.stdout or "")[:600])
    if r.stderr.strip():
        print("stderr:", r.stderr.strip()[-800:])
