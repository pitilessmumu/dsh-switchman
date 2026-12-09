# coding: utf-8
"""sources.py → 册\\来源.py、selfdesc.py → 册\\自述.py（咀嚼层第四、五份）2026-11-13 00:0x"""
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
    assert 旧 in s, "没找到要改的段：%r" % 旧[:50]
    写(p, s.replace(旧, 新))


os.makedirs(BK, exist_ok=True)
for p in [os.path.join(V3, "sources.py"), os.path.join(V3, "selfdesc.py"),
          os.path.join(V3, "hybrid.py"), os.path.join(V3, "db-build.py")]:
    shutil.copy2(p, os.path.join(BK, os.path.basename(p)))
print("备份 4 份")

# ── 来源 ───────────────────────────────────────────────────────────────
shutil.move(os.path.join(V3, "sources.py"), os.path.join(册, "来源.py"))
p = os.path.join(册, "来源.py")
s = 读(p)
s = s.replace('"""sources —— ', '"""来源（原 sources.py）—— ')
s = s.replace("import config   # noqa: E402  拔脐带：来源表跟着 V3 的库走，不读 V2 的 来源.json\nLAB = Path(config.LAB)",
              "from . import 路径  # 罐子里的路径只问这一册\nLAB = 路径.沙箱()")
s = s.replace("HERE = Path(__file__).resolve().parent\n", "")
s = s.replace("要收请见 sources.py 文件头。", "要收请见 来源.py 文件头。")
i = s.find("def main():")
if i > 0:
    s = s[:i].rstrip() + "\n"
写(p, s)
assert "config." not in 读(p)
print("来源.py：路径问 路径，去掉自跑的 main")

# ── 自述 ───────────────────────────────────────────────────────────────
shutil.move(os.path.join(V3, "selfdesc.py"), os.path.join(册, "自述.py"))
p = os.path.join(册, "自述.py")
s = 读(p)
s = s.replace('"""selfdesc.py —— ', '"""自述（原 selfdesc.py）—— ')
s = s.replace('import config\nWS = str(config.WS)\nPATH = os.path.join(str(config.DB.parent), "selfdesc.json")',
              'from . import 路径  # 罐子里的路径只问这一册\nWS = str(路径.根())\nPATH = str(路径.库v3().parent / "selfdesc.json")')
写(p, s)
assert "config." not in 读(p)
print("自述.py：路径问 路径")

# ── 调用方 ─────────────────────────────────────────────────────────────
p = os.path.join(V3, "hybrid.py")
s = 读(p)
s = s.replace("import selfdesc as _sd\n", "from run.共用.册 import 自述 as _sd\n")
s = s.replace("import selfdesc as _sd2\n", "from run.共用.册 import 自述 as _sd2\n")
s = s.replace("import sources\n", "from run.共用.册 import 来源\n")
s = s.replace("sources.allow_group()", "来源.allow_group()")
s = s.replace("sources.filter_segs(", "来源.filter_segs(")
s = s.replace("（sources.gate）", "（来源.gate）")
写(p, s)
p = os.path.join(V3, "db-build.py")
s = 读(p)
s = s.replace("import sources\n", "from run.共用.册 import 来源\n")
s = s.replace("sources.sweep(", "来源.sweep(")
写(p, s)
print("hybrid / db-build：改成从册里按名字拿")

# ── 登记 ───────────────────────────────────────────────────────────────
p = os.path.join(V3, "run", "共用", "__init__.py")
s = 读(p)
if "来源" not in s:
    s = s.replace("from .册 import 路径, 外呼, 钟, 切词, 切句, 段号索引",
                  "from .册 import 路径, 外呼, 钟, 切词, 切句, 段号索引, 来源, 自述")
    s = s.replace('注册.记("段号索引", 段号索引.load, "常设四册的认路标记：册 → [(短名, 按什么话来这节)]")',
                  '注册.记("段号索引", 段号索引.load, "常设四册的认路标记：册 → [(短名, 按什么话来这节)]")\n'
                  '注册.记("来源", 来源.filter_segs, "来源登记表：给一批段，回该收的（群聊默认拒收）")\n'
                  '注册.记("自述", 自述.scores, "按自述句给候选段加分（救长段的换说法）")')
    写(p, s)
    print("共用登记：加了 来源 / 自述")

改过 = [os.path.join(册, "来源.py"), os.path.join(册, "自述.py"), p,
        os.path.join(V3, "hybrid.py"), os.path.join(V3, "db-build.py")]
坏 = 0
for q in 改过:
    r = subprocess.run([PY, "-m", "py_compile", q], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        坏 += 1
        print("编译失败", os.path.basename(q), r.stderr[-300:])
print("编译：坏 %d" % 坏)

for 命令 in (["清单"], ["注入", "来源和自述还接得上吗"]):
    r = subprocess.run([PY, os.path.join(V3, "run", "main", "main.py")] + 命令,
                       capture_output=True, text=True, encoding="utf-8")
    print("main %s 退 %d｜%s" % (命令[0], r.returncode, (r.stdout or "").strip().splitlines()[0][:60] if r.stdout.strip() else ""))
