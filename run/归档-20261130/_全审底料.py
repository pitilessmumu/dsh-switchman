# 代码全审的底料：只看形状，不下结论
#   1) 每册行数、最长的几段 2) 吞异常的 except（裸 except / except: pass）
#   3) 同名函数在多册里各写一份 4) 从没被别处引用的公开函数
import os, re, io, ast, collections

根 = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run")
跳 = ("backups", "tmp", "__pycache__", "sandbox")
files = []
for d, ds, fs in os.walk(根):
    ds[:] = [x for x in ds if x not in 跳 and not x.startswith(".")]
    for f in fs:
        if f.endswith(".py"):
            files.append(os.path.join(d, f))
files.sort()

out = io.StringIO()
行数 = {}
裸, 吞, 长函, 错名 = [], [], [], collections.defaultdict(list)
定义 = collections.defaultdict(list)      # 函数名 -> [(文件, 行, 长度)]
总行 = 0
py = {}
for p in files:
    src = open(p, encoding="utf-8", errors="replace").read()
    py[p] = src
    n = src.count("\n") + 1
    行数[os.path.relpath(p, 根)] = n
    总行 += n
    try:
        tree = ast.parse(src)
    except SyntaxError as e:
        错名[os.path.relpath(p, 根)].append("语法错：%s" % e)
        continue
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler):
            t = node.type
            if t is None:
                裸.append((os.path.relpath(p, 根), node.lineno))
            body = node.body
            if len(body) == 1 and isinstance(body[0], ast.Pass):
                吞.append((os.path.relpath(p, 根), node.lineno))
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            ln = (node.end_lineno or node.lineno) - node.lineno + 1
            定义[node.name].append((os.path.relpath(p, 根), node.lineno, ln))
            if ln >= 80:
                长函.append((ln, os.path.relpath(p, 根), node.lineno, node.name))

out.write("册数 %d　合计 %d 行\n\n" % (len(files), 总行))
out.write("=== 最长的十册 ===\n")
for k, v in sorted(行数.items(), key=lambda x: -x[1])[:10]:
    out.write("  %-28s %5d\n" % (k, v))

out.write("\n=== 裸 except（共 %d 处，前 25）===\n" % len(裸))
for f, l in 裸[:25]:
    out.write("  %s:%d\n" % (f, l))

out.write("\n=== except: pass（共 %d 处，前 25）===\n" % len(吞))
for f, l in 吞[:25]:
    out.write("  %s:%d\n" % (f, l))

out.write("\n=== 超过 80 行的函数（共 %d 个，前 25）===\n" % len(长函))
for ln, f, l, name in sorted(长函, reverse=True)[:25]:
    out.write("  %-5d %s:%d %s\n" % (ln, f, l, name))

out.write("\n=== 同名函数出现两册以上（可能是同一件事两份写法）===\n")
多 = {k: v for k, v in 定义.items() if len({x[0] for x in v}) >= 2 and not k.startswith("_")}
for k in sorted(多):
    out.write("  %-18s %s\n" % (k, " / ".join("%s:%d(%d行)" % x for x in 多[k])))

out.write("\n=== 没被别处引用的公开函数（可能是死代码，前 40）===\n")
全部源 = "\n".join(py.values())
死 = []
for k, v in 定义.items():
    if k.startswith("_"):
        continue
    for f, l, ln in v:
        用 = len(re.findall(r"\b%s\b" % re.escape(k), 全部源))
        if 用 <= 1:          # 只有定义自己那一次
            死.append((f, l, k))
for f, l, k in 死[:40]:
    out.write("  %s:%d %s\n" % (f, l, k))
out.write("\n死代码候选合计 %d 个\n" % len(死))

if 错名:
    out.write("\n=== 语法错 ===\n")
    for k, v in 错名.items():
        out.write("  %s %s\n" % (k, v))

p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_全审底料.txt")
open(p, "w", encoding="utf-8").write(out.getvalue())
print("写到", p, "｜册", len(files), "行", 总行, "｜裸except", len(裸), "｜吞", len(吞), "｜长函数", len(长函), "｜死代码候选", len(死))
