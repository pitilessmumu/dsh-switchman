# coding: utf-8
"""把 corpus.py 搬进 共用\\册\\切词.py —— 2026-11-13 00:0x（第一份，三拍一次走完）

顺序：备份 → 路径册加两条 → 挪文件 → 改切词自己 → 登记 → 改调用方 → 编译 → 跑考卷
只做 corpus 这一份。别的目录一个字都不动。
"""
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


def 换(p, 旧, 新, 必须=True):
    s = 读(p)
    if 旧 not in s:
        if 必须:
            raise SystemExit("要改的那段没找到：%s\n%r" % (os.path.basename(p), 旧[:60]))
        return False
    写(p, s.replace(旧, 新))
    return True


# ── 一、备份 ───────────────────────────────────────────────────────────────
调用方 = ["check-layer1.py", "countq.py", "db-build.py", "db.py", "freshness.py", "hybrid.py",
        "pool.py", "qexpand.py", "quiz.py", "recall.py", "rerank.py", "vec.py", "vec_eval.py", "自查.py"]
要备 = [os.path.join(V3, n) for n in 调用方] + [
    os.path.join(V3, "corpus.py"),
    os.path.join(V3, "词表.txt"),
    os.path.join(V3, "run", "共用", "__init__.py"),
    os.path.join(V3, "run", "共用", "册", "路径.py"),
    os.path.join(V3, "run", "模块", "注入", "__init__.py"),
]
os.makedirs(BK, exist_ok=True)
for p in 要备:
    if os.path.exists(p):
        目标 = os.path.join(BK, os.path.basename(p) if "注入" not in p else "注入__init__.py")
        shutil.copy2(p, 目标)
print("备份 %d 份 → %s" % (len(要备), BK))

# ── 二、路径册：加「沙箱」「语料」「话题」──────────────────────────────────
路径p = os.path.join(册, "路径.py")
s = 读(路径p)
if "沙箱" not in s:
    s = s.replace('''    "库记忆": "memory-lab/index/mem.db",
}''', '''    "库记忆": "memory-lab/index/mem.db",
    "沙箱": "sandbox-v3",
}''')
    s = s.replace("from pathlib import Path", "import os\nfrom pathlib import Path")
    s += '''

# DECISION: 沙箱那几样也收进登记表 | when: 2026-11-13 | cause: 切词搬进册以后不许再 import 外面那份 config
def 沙箱():
    """V3 沙箱：语料、话题、密钥都在这儿。显式给了 ERXIA_SANDBOX 就用它（跟 config 同一条口径）。"""
    显式 = os.environ.get("ERXIA_SANDBOX")
    return Path(显式) if 显式 else _底下("沙箱")


def 语料():
    return 沙箱() / "origin" / "corpus"


def 话题():
    return 沙箱() / "origin" / "topics.md"
'''
    写(路径p, s)
    print("路径册：加了 沙箱/语料/话题")
else:
    print("路径册：已经有了，跳过")

# ── 三、挪文件 ─────────────────────────────────────────────────────────────
旧corpus = os.path.join(V3, "corpus.py")
新切词 = os.path.join(册, "切词.py")
if os.path.exists(旧corpus):
    shutil.move(旧corpus, 新切词)
    print("corpus.py → 共用\\册\\切词.py")
旧词表 = os.path.join(V3, "词表.txt")
新词表 = os.path.join(册, "词表.txt")
if os.path.exists(旧词表):
    shutil.move(旧词表, 新词表)
    print("词表.txt → 共用\\册\\词表.txt")

# ── 四、改切词自己 ─────────────────────────────────────────────────────────
s = 读(新切词)
s = s.replace("数据来源（路径见 config.py）：", "数据来源（路径问 共用\\册\\路径.py，不再问外面那份 config）：")
s = s.replace("import config  # 路径统一从 config 取（config.py 不 import 本项目任何模块，不会循环依赖）",
              "from . import 路径  # 罐子里的路径只问这一册；外面那份 config 不再认识我")
s = s.replace("""ROOT = config.ROOT
ORIGIN = config.ORIGIN
TOPICS = config.TOPICS
CORPUS = config.CORPUS""",
              """ROOT = 路径.根()
ORIGIN = 路径.沙箱() / "origin"
TOPICS = 路径.话题()
CORPUS = 路径.语料()""")
s = s.replace('sys.exit("缺语料目录：" + str(CORPUS))',
              'raise FileNotFoundError("缺语料目录：" + str(CORPUS))')
s = s.replace('sys.exit("缺事表：" + str(TOPICS))',
              'raise FileNotFoundError("缺事表：" + str(TOPICS))')
if "def 词表路径()" not in s:
    s = s.replace('''def vocab_version():''', '''def 词表路径():
    """词表在哪儿：它跟我睡一个抽屉。别人要比词表新旧就问这里，别自己拼路径。"""
    return WORDLIST


def vocab_version():''')
写(新切词, s)
assert "config." not in 读(新切词), "切词里还留着 config."
print("切词.py：路径改成问 路径，sys.exit 改成抛，加了 词表路径()")

# ── 五、共用登记 ───────────────────────────────────────────────────────────
initp = os.path.join(V3, "run", "共用", "__init__.py")
s = 读(initp)
if "切词" not in s:
    s = s.replace("from .册 import 路径, 外呼, 钟", "from .册 import 路径, 外呼, 钟, 切词")
    s = s.replace('注册.记("现在", 钟.现在)',
                  '注册.记("现在", 钟.现在)\n注册.记("切词", 切词.terms, "把一句话切成词（1-gram + 2-gram，词表最长匹配）")')
    写(initp, s)
    print("共用登记：加了名字「切词」")
else:
    print("共用登记：已经有切词，跳过")

# ── 六、改根上的调用方 ─────────────────────────────────────────────────────
for n in 调用方:
    p = os.path.join(V3, n)
    s = 读(p)
    原 = s
    s = s.replace("from corpus import", "from run.共用.册.切词 import")
    s = re.sub(r"(?m)^(\s*)import corpus\b", r"\1from run.共用.册 import 切词", s)
    s = re.sub(r"\bcorpus\.", "切词.", s)
    # 注释里那句「走 corpus.terms()」之类已经跟着换过，不用管
    if s != 原:
        写(p, s)
        print("改调用方：%s" % n)

# 词表跟着切词搬进册了：freshness 里那条「按本文件位置拼词表」会静默失效（OSError 被吞），必须一起改
fr = os.path.join(V3, "freshness.py")
换(fr, 'WORDLIST = os.path.join(HERE, "词表.txt")',
   'from run.共用.册 import 切词 as _切词   # 词表跟着切词搬进册了，别再按本文件位置拼\n'
   'WORDLIST = str(_切词.词表路径())')
print("freshness：词表路径改成问 切词")

# check-layer1 的静态断言也跟着换口径
ck = os.path.join(V3, "check-layer1.py")
s = 读(ck)
s = s.replace("'corpus.terms(' in src or 'corpus.terms()' in src",
              "'切词.terms(' in src or '切词.terms()' in src")
s = s.replace("ck_true('%s 借 corpus.terms' % name", "ck_true('%s 借 切词.terms' % name")
s = s.replace("封的是什么：corpus.py（词表最长匹配 + jieba 兜底）", "封的是什么：切词.py（词表最长匹配 + jieba 兜底，原 corpus.py）")
写(ck, s)
print("check-layer1：断言口径改成 切词.terms")

# ── 七、注入模块（run 里唯一伸手拿旧件的）──────────────────────────────────
注入p = os.path.join(V3, "run", "模块", "注入", "__init__.py")
s = 读(注入p)
s = s.replace('''# 临时依赖：corpus / hybrid / db / relay 这几件还没搬进库，仍住在工地根（v3）上。''',
              '''# 临时依赖：hybrid / db / relay 这几件还没搬进库，仍住在工地根（v3）上。
# 切词已经进册了（2026-11-13），从册里按名字拿，不再走 _件("corpus")。''')
s = s.replace('''if _旧件根 not in sys.path:
    sys.path.insert(0, _旧件根)''', '''if _旧件根 not in sys.path:
    sys.path.insert(0, _旧件根)

from 共用.册 import 切词  # 切词已进册，按名字拿''')
s = s.replace('return 备料.get("分词") or _件("corpus").terms', 'return 备料.get("分词") or 切词.terms')
s = s.replace('return 备料.get("打分") or _件("corpus").bm25', 'return 备料.get("打分") or 切词.bm25')
s = s.replace('db, corpus = _件("db"), _件("corpus")\n        n, df = db.vocab()\n        return corpus.query_plan(问, df, n)["err"] is None',
              'db = _件("db")\n        n, df = db.vocab()\n        return 切词.query_plan(问, df, n)["err"] is None')
s = s.replace('got = f() if f else _件("corpus").parse_segments()', 'got = f() if f else 切词.parse_segments()')
if "corpus" in s:
    print("⚠️ 注入里还留着 corpus：")
    for i, line in enumerate(s.splitlines(), 1):
        if "corpus" in line:
            print("   %d: %s" % (i, line.strip()))
写(注入p, s)

# ── 八、编译 + 考卷 ────────────────────────────────────────────────────────
改过 = [新切词, 路径p, initp, 注入p] + [os.path.join(V3, n) for n in 调用方]
坏 = 0
for p in 改过:
    r = subprocess.run([PY, "-m", "py_compile", p], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        坏 += 1
        print("编译失败 %s\n%s" % (os.path.basename(p), r.stderr[-400:]))
print("编译：%d 份，坏 %d 份" % (len(改过), 坏))

r = subprocess.run([PY, os.path.join(V3, "check-layer1.py")], capture_output=True, text=True, encoding="utf-8")
print("考卷退 %d" % r.returncode)
print((r.stdout or "").strip()[-1500:])
if r.stderr.strip():
    print("stderr:", r.stderr.strip()[-600:])
