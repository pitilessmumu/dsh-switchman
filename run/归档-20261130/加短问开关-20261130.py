"""给考卷加 --短问 开关（第 68 条）：只跑每题手写的短问，看检索本身的力气。"""
import ast
import io
import os

p = os.path.join(os.getcwd(), ".dsh-switchman", "v3", "run", "模块", "量具", "__init__.py")
s = io.open(p, encoding="utf-8").read()

# ① 开关
旧 = '    verbose = "-v" in argv'
新 = ('    verbose = "-v" in argv\n'
      '    短问模式 = "--短问" in argv     # 只跑短问集里那些手写短问（第 68 条）')
assert s.count(旧) == 1, s.count(旧)
s = s.replace(旧, 新)

# ② 明细行打出真正用的查询
旧2 = "分, q, 说明(锚)"
if s.count(旧2) == 1:
    s = s.replace(旧2, "分, q用, 说明(锚)")
    标 = "改了明细行"
elif s.count("分, q,") == 1:
    s = s.replace("分, q,", "分, q用,")
    标 = "改了明细行（简写）"
else:
    标 = "明细行没找到，跳过"

ast.parse(s)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("开关加了；", 标)
