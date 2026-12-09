# coding: utf-8
"""attrib.py → 册\\归属.py（归属判据归库；顺手把 vec / db-build 从死路上接回来）2026-11-13 00:0x"""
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


def 换(p, 旧, 新):
    s = 读(p)
    assert 旧 in s, "没找到：%s :: %r" % (os.path.basename(p), 旧[:60])
    写(p, s.replace(旧, 新))


要备 = [os.path.join(V3, "旧", "run", "attrib.py"), os.path.join(V3, "vec.py"),
        os.path.join(V3, "db-build.py"), os.path.join(V3, "pages.py"),
        os.path.join(V3, "run", "模块", "切页", "__init__.py"),
        os.path.join(V3, "run", "模块", "摘原话", "__init__.py"),
        os.path.join(V3, "run", "共用", "__init__.py"),
        os.path.join(V3, "run", "共用", "自检.py")]
os.makedirs(BK, exist_ok=True)
for p in 要备:
    shutil.copy2(p, os.path.join(BK, "归属-" + os.path.basename(os.path.dirname(p)) + "-" + os.path.basename(p)))
print("备份 %d 份" % len(要备))

shutil.move(os.path.join(V3, "旧", "run", "attrib.py"), os.path.join(册, "归属.py"))
p = os.path.join(册, "归属.py")
s = 读(p)
if not s.lstrip().startswith("# coding") and '"""' in s:
    pass
s = s.replace('"""attrib ——', '"""归属（原 attrib.py）——', 1)
写(p, s)
print("attrib.py（旧\\run 里那份）→ 共用\\册\\归属.py")

# vec：接回来
p = os.path.join(V3, "vec.py")
s = 读(p)
s = s.replace("import attrib   # noqa: E402  子代理判据只认这一份，不在这里另写前缀表",
              "from run.共用.册.归属 import is_subagent  # noqa: E402  判据只在册里一份")
s = s.replace('return (s.get("kind") or "") == "子代理" or attrib.is_subagent(s.get("text") or "")',
              'return (s.get("kind") or "") == "子代理" or is_subagent(s.get("text") or "")')
写(p, s)

# db-build
p = os.path.join(V3, "db-build.py")
s = 读(p)
s = s.replace("import attrib   # noqa: E402  —— 归属判据只认这一份，子代理那类也由它判",
              "from run.共用.册.归属 import is_subagent  # noqa: E402  —— 判据只在册里一份")
s = s.replace('attrib.is_subagent(s["text"])', 'is_subagent(s["text"])')
写(p, s)

# pages
p = os.path.join(V3, "pages.py")
s = 读(p)
s = s.replace('sys.path.insert(0, os.path.join(HERE, "run"))              # attrib 在 run 里\n', "")
s = s.replace("from attrib import is_program, is_subagent  # noqa: E402",
              "from run.共用.册.归属 import is_program, is_subagent  # noqa: E402")
写(p, s)

# 切页：把那条「插线上」删掉
p = os.path.join(V3, "run", "模块", "切页", "__init__.py")
s = 读(p)
s = s.replace('''# 临时依赖：归属判据（哪句话才算木木说的）还在 共用.调("线上")\\attrib.py，
# 共用.调("归属") 目前只登记了位置、还调不到。所以把「线上」插进 sys.path 一次再 import，
# 等归属搬进共用，这一段连同下面的 from attrib 一起删掉，改成 共用.调("归属", ...)。
# 这是全文件唯一一处往 sys.path 加东西（除上面那条兜底找共用的）。
_线上 = str(共用.调("线上"))
if _线上 not in sys.path:
    sys.path.insert(0, _线上)
from attrib import is_human, is_program  # noqa: E402''',
              '''# 归属判据已经进册（2026-11-13），不再往 sys.path 插「线上」。
from 共用.册.归属 import is_human, is_program  # noqa: E402''')
写(p, s)

# 摘原话
p = os.path.join(V3, "run", "模块", "摘原话", "__init__.py")
s = 读(p)
s = s.replace('''# 临时依赖：归属判据（哪句才算木木说的）还在 .dsh-switchman\\run\\attrib.py，
# 共用.调("归属") 现在抛 NotImplementedError。所以把 .dsh-switchman\\run（就是 共用.调("线上")）
# 插进 sys.path 一次、import 它；等归属模块搬进 共用，这一段和下面的 from attrib 一起删掉，
# 改成 共用.调("归属", ...)。这里是全文件唯一一处往 sys.path 加 .dsh-switchman\\run。
_线上 = str(共用.调("线上"))
if _线上 not in sys.path:
    sys.path.insert(0, _线上)
from attrib import is_human  # noqa: E402''',
              '''# 归属判据已经进册（2026-11-13），不再往 sys.path 插「线上」。
from 共用.册.归属 import is_human  # noqa: E402''')
写(p, s)

# 共用：归属变成真名字，从「待搬」里摘掉
p = os.path.join(V3, "run", "共用", "__init__.py")
s = 读(p)
s = s.replace('from .册 import 路径, 外呼, 钟, 切词, 切句, 段号索引, 来源, 自述',
              'from .册 import 路径, 外呼, 钟, 切词, 切句, 段号索引, 来源, 自述, 归属')
s = s.replace('注册.记("自述", 自述.scores, "按自述句给候选段加分（救长段的换说法）")',
              '注册.记("自述", 自述.scores, "按自述句给候选段加分（救长段的换说法）")\n'
              '注册.记("归属", 归属.is_human, "说一段话是谁讲的：程序、子代理、还是木木本人")')
s = s.replace('    "归属": ("页册 attrib.py", "说一段话是谁讲的：程序、子代理、还是木木本人"),\n', "")
写(p, s)

# 自检：把 要(attrib.py) 那条改成问名字
p = os.path.join(V3, "run", "共用", "自检.py")
s = 读(p)
s = s.replace('试("调 要(attrib.py)", lambda: 共用.调("要", "attrib.py"))',
              '试("调 归属", lambda: 共用.调("归属", "人", "随便一句话"))')
写(p, s)
print("调用方 5 处改完")

改过 = [os.path.join(册, "归属.py")] + 要备[1:]
坏 = 0
for q in 改过:
    r = subprocess.run([PY, "-m", "py_compile", q], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        坏 += 1
        print("编译失败", os.path.basename(q), r.stderr[-300:])
print("编译：坏 %d" % 坏)

r = subprocess.run([PY, "-c", "import sys; sys.path.insert(0, r'%s'); import vec; print('vec 活了', vec.MODEL.name)" % V3],
                   capture_output=True, text=True, encoding="utf-8")
print("vec 导入退 %d｜%s" % (r.returncode, (r.stdout or r.stderr).strip().splitlines()[-1][:80]))
for 命令 in (["清单"],):
    r = subprocess.run([PY, os.path.join(V3, "run", "main", "main.py")] + 命令,
                       capture_output=True, text=True, encoding="utf-8")
    print("main 清单 退 %d｜%s" % (r.returncode, (r.stdout or "").splitlines()[0][:40]))
