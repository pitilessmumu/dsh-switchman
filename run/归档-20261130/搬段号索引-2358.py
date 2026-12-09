# coding: utf-8
"""把 sectindex.py 搬进 共用\\册\\段号索引.py —— 2026-11-13 00:0x（咀嚼层第三份）"""
import io
import os
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
V3 = os.path.join(W, ".dsh-switchman", "v3")
册 = os.path.join(V3, "run", "共用", "册")
BK = r"E:\家里备份\backups\v3-搬咀嚼层-20261113-0000"
PY = io.open(os.path.join(W, ".dsh-switchman", "memory", "python-path.txt"), encoding="utf-8").read().strip()


def 读(p):
    return io.open(p, encoding="utf-8").read()


def 写(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)


os.makedirs(BK, exist_ok=True)
for p in [os.path.join(V3, "sectindex.py"), os.path.join(V3, "route.py")]:
    shutil.copy2(p, os.path.join(BK, os.path.basename(p)))
print("备份 2 份")

旧 = os.path.join(V3, "sectindex.py")
新 = os.path.join(册, "段号索引.py")
if os.path.exists(旧):
    shutil.move(旧, 新)
    print("sectindex.py → 共用\\册\\段号索引.py")

s = 读(新)
s = s.replace('''"""sectindex —— 常设四册的「认路标记」读成结构，给定位层分层用。''',
              '''"""段号索引（原 sectindex.py）—— 常设四册的「认路标记」读成结构，给定位层分层用。''')
s = s.replace("import config\nWS = str(config.WS)\nDESC = os.path.join(WS, \"记忆\", \"节描述.md\")",
              "from . import 路径  # 罐子里的路径只问这一册\nDESC = str(路径.记忆() / \"节描述.md\")")
# 模块不给自己留 main：import 期不干活，也不 print
i = s.find('if __name__ == "__main__":')
if i > 0:
    s = s[:i].rstrip() + "\n"
写(新, s)
assert "config." not in 读(新), "段号索引里还留着 config."
print("段号索引：路径改成问 路径，去掉自跑的 main 块")

# route.py 里那两行
p = os.path.join(V3, "route.py")
s = 读(p)
s = s.replace("import sectindex\n_SECTS = sectindex.load()",
              "from run.共用.册 import 段号索引\n_SECTS = 段号索引.load()")
写(p, s)
print("route：改成从册里按名字拿")

# 共用登记
p = os.path.join(V3, "run", "共用", "__init__.py")
s = 读(p)
if "段号索引" not in s:
    s = s.replace("from .册 import 路径, 外呼, 钟, 切词, 切句",
                  "from .册 import 路径, 外呼, 钟, 切词, 切句, 段号索引")
    s = s.replace('注册.记("切句", 切句.cut, "一句话切成小句（句末硬断 / 呼语软断 / 时间锚看句首）")',
                  '注册.记("切句", 切句.cut, "一句话切成小句（句末硬断 / 呼语软断 / 时间锚看句首）")\n'
                  '注册.记("段号索引", 段号索引.load, "常设四册的认路标记：册 → [(短名, 按什么话来这节)]")')
    写(p, s)
    print("共用登记：加了名字「段号索引」")

改过 = [新, p, os.path.join(V3, "route.py"), os.path.join(V3, "run", "共用", "__init__.py")]
坏 = 0
for q in 改过:
    r = subprocess.run([PY, "-m", "py_compile", q], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        坏 += 1
        print("编译失败", os.path.basename(q), r.stderr[-300:])
print("编译：坏 %d" % 坏)

# 真跑：route 能不能 import（它一 import 就会跑 _SECTS = 段号索引.load()）
r = subprocess.run([PY, "-c", "import sys; sys.path.insert(0, r'%s'); import route; print('route ok', sum(len(v) for v in route._SECTS.values()), '节')" % V3],
                   capture_output=True, text=True, encoding="utf-8")
print("route 导入退 %d" % r.returncode)
print((r.stdout or "").strip()[-300:])
if r.stderr.strip():
    print("stderr:", r.stderr.strip()[-500:])
