# coding: utf-8
"""这一轮的落盘三件：计划里补进度、现场补流水、轴上补一行。一次性工具。"""
import io

基 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"


def 读(p):
    return io.open(p, encoding="utf-8").read()


def 写(p, s):
    io.open(p, "w", encoding="utf-8", newline="\n").write(s)


# ── 一、计划：在「## 进度」下面插这一轮 ──────────────────────────────
计划 = 基 + r"\.dsh-switchman\v3\说明\咀嚼层收进屋-计划-20261112.md"
行 = 读(计划).splitlines()
assert 行[6].startswith("## 进度"), 行[6]
assert 行[8].startswith("- 2026-11-13"), 行[8]

块 = """- 2026-11-13 00:05-00:17 **语义（vec）、影子（shadow）搬完，两个咬点一起解开**：`册\\语义.py`（原 vec.py）、`册\\影子.py`（原 shadow.py），清单 24 个名字（多了 语义 / 建语义 / 认时间）。`路径` 登记表新增 模型 / 索引 两个名字，`索引v3()`、`索引记忆()`、`模型()` 三个问法；`build` 不再 print，改成回一份账，人话交给 main 新子命令 `建语义`。
  - 咬点一：`切句` 在函数里 `import route` 借时间词表——把 route 里 NAMES/parse_time/HOURS/RE_CLOCK/parse_hours 整段拆成 `册\\时间词.py`，route 改成从册里拿，切句改认册里这份（函数里那四个重复 import 收掉）。时间词本来就是所有屋都要先吃的底料，归库层正对。
  - 咬点二：`外呼.问智谱` 把工地根插进 sys.path 再借 `route.chat`——真调用搬进 `册\\外呼.py`（地址、模型名、密钥只在那一册），route 的终判改成问 `外呼.chat`。册里现在一处 sys.path 都没有（只剩 `自检.py` 这个自跑小工具）。
  - 验（真入口跑的，不是只看 import）：`建语义 --强` 6856 段 / 子代理 355 段不进池 / 11205 块 / 129.1 秒 / 21.3 MB；`main.py 智谱 "只回两个字：收到"` 回「收到」；`route.parse_time('今天上午')`、`sects()` 4 册、`pool.candidates('球跑一阵就不动了')` 8 候选（字面 8、语义最高 0.678）都对；清单 24、考卷 33、写轴 0、注入 20 行。
  - `vec_eval.py` 没人要了，挪进 `旧\\`。v3 根 36 → 33 份 .py，册里 16 → 19 份。
  - 下一份卡在依赖上：`pool` 还压在 v3 根上，它咬 `db`（存储册）——顺序得是 db → pool → rerank → hybrid，不能照原计划先搬 pool。
""".splitlines()
新计划 = 行[:8] + 块 + [""] + 行[8:]
写(计划, "\n".join(新计划) + "\n")
print("计划 +%d 行" % (len(新计划) - len(行)))

# ── 二、现场：末尾补这一轮 ────────────────────────────────────────
现场 = 基 + r"\记忆\现场.md"
补 = """
## 00:05-00:17 · 语义、影子搬进册；切句→route、外呼→route.chat 两个咬点解开

先清两处没用的插路径：`db-build.py` 那条删了，`vec.py` 那条跟着搬文件一起没了（改成问 `路径`，不再插目录）。

语义（原 vec.py）搬进 `册\\语义.py`：MODEL/INDEX 两个常量改成 `路径.模型()` / `路径.索引v3()`（登记表新增 模型、索引 两个名字），`build` 里的 print 全改成回一份账，人话落户到 main 的新子命令 `建语义`。影子（原 shadow.py）搬进 `册\\影子.py`，数据从 `路径.索引记忆()` 读，嵌入只认 `语义` 那一把刀。清单 24 个名字。

第一遍真跑 `建语义 --强` 就炸：`No module named 'route'`。两个老咬点露出来了——`切句` 在函数里 `import route` 借时间词表；`外呼.问智谱` 把工地根插进 sys.path 再借 `route.chat`。册反过来咬工地根，主程序那条路上根本走不通（以前都从 v3 根起脚本，所以从没露过）。

解第一个：route 里 NAMES/parse_time/HOURS/RE_CLOCK/parse_hours 整段拆成 `册\\时间词.py`，route 改成从册里拿，切句改认册里这份。时间词本来就是所有屋先吃的底料，归库层正对。踩了个坑：删重复 import 的脚本把 `try:` 的壳留下了、把身子删了，IndentationError——按行删要连壳一起删，不能只删「那一行长得一样的」。

解第二个：`chat` 的真调用搬进 `册\\外呼.py`，地址、模型名、密钥只写在那里面；route 的终判改成问 `外呼.chat`。册里现在一处 sys.path 都没有。

验：`建语义 --强` 真跑通（6856 段、子代理 355 段不进池、11205 块、129.1 秒、21.3 MB）；`main.py 智谱 "只回两个字：收到"` 回「收到」；`route.parse_time`、`sects()` 4 册、`pool.candidates` 8 候选（语义最高 0.678）、注入 20 行都对；清单 24、考卷 33、写轴 0。`vec_eval.py` 挪进 `旧\\`。v3 根 36 → 33，册里 16 → 19。

下一步卡在依赖上：`pool` 还压在 v3 根上，它咬 `db`（存储册），所以顺序是 db → pool → rerank → hybrid，不能照原计划先搬 pool。
"""
写(现场, 读(现场).rstrip("\n") + "\n" + 补)
print("现场 +%d 字" % len(补))

# ── 三、轴：这一天补一行 ──────────────────────────────────────────
轴 = 基 + r"\.dsh-switchman\axis-work\segments\2026-11-13.md"
一行 = ("- A 00:05-00:17 [aef2fa70] 做了什么：把 语义（vec）、影子（shadow）搬进册，"
        "顺手把 切句→route、外呼→route.chat 两个咬点解开（时间词拆成册里一份、chat 真调用搬进外呼），"
        "新增 main 子命令「建语义」｜聊了什么：木木定的先做 B 堆、搬的必须是 V3 那份、先解咬点再一只一只塞｜"
        "停在哪：pool 还压在 v3 根上，它咬 db，下一步 db → pool → rerank → hybrid｜用量：~55k tokens\n")
写(轴, 读(轴) + 一行)
print("轴 +1 行")
