# coding: utf-8
"""补 2026-11-13 段文件里 00:00:12 那一行 + 接力顶部插一块"""
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
W = r"C:\Users\user\Documents\deepseek-harness\default-workspace"

行 = ("- A 00:00:12-00:05 [aef2fa70] "
      "做了什么：把归属判据 attrib.py 从 v3\\旧\\run 搬进 共用\\册\\归属.py（搬的是 V3 那份四条判据齐全的，"
      "不是 V2 线上那份缺「子代理回执」的），vec 从「import attrib 断了」的死路上接回来，"
      "db-build/pages/切页/摘原话 四处改成从册里拿——切页和摘原话原来是把「线上」插进 sys.path 去借 V2 那份，"
      "8 行临时依赖整块删掉；又审了一遍 v3 还往外借什么，只剩写轴借 V2 的 轴模块.py。"
      "｜聊了什么：木木先问 C 堆（嘴上说成 CD，我按 C 堆接的），我把 14 份只搬走 5 份、剩下 9 份各拴着什么讲了一遍；"
      "他问 B 堆进度（5/15），定「先把 B 堆做到位，再谈 C 堆」；接着立了一条线：确保做的是 V3 的不是 V2 的，"
      "别做着做着做回 V2；最后把三份咬合的处理法说定——先把咬点解开、再一只一只塞，并叫我把上下文压掉直接开工。"
      "｜停在哪：vec/pool/shadow 三份一份没动；卡点是 db-build.py:33 和 vec.py:24 还各有一句没用的 "
      "sys.path.insert(HERE/\"run\")，vec 那条不能直接删（它要 import run.共用.册.归属，得把插入换成 HERE）。"
      "｜用量：~60k tokens\n")

p = os.path.join(W, ".dsh-switchman", "axis-work", "segments", "2026-11-13.md")
io.open(p, "w", encoding="utf-8", newline="").write(行)
print("段文件：1 行 %d 字节" % os.path.getsize(p))

块 = """## 压缩交接 — 2026-11-13 00:05

- 上一轮干了什么：归属判据 attrib.py 从 `v3\\旧\\run` 搬进 `共用\\册\\归属.py`（搬的是 V3 那份 4922 字节、四条判据齐全的；V2 线上那份只有 2801 字节、缺「子代理回执」一条）。`vec` 从死路接回来（它 import attrib 断了，被 try 包着所以一直不报错），`db-build`/`pages` 改从册里拿，`切页`/`摘原话` 把「把线上插进 sys.path 借 attrib」那 8 行整块删掉。四把尺全绿：清单 21 个名字、考卷 33 条、写轴 0 条、切页/摘原话/注入 0 条。v3 根 36 份、册里 16 份。
- 哪儿没做完、卡在哪：`vec`/`pool`/`shadow` 三份一份没动。审完 v3 还往外借的只剩 `run\\模块\\写轴\\__init__.py:63` 把「线上」插进 sys.path 去 import V2 的 `轴模块.py`（改前留底/原子写/刷视图），要等轴模块自己搬进库才消。另外 `db-build.py:33`、`vec.py:24` 各有一句没用的 `sys.path.insert(HERE/"run")`：是 v3 自己肚里的、不是借 V2，但该清；**vec 那条不能直接删**——它要 `import run.共用.册.归属`，得先往 sys.path 插 v3（HERE）而不是 HERE/"run"，否则单独跑 `python vec.py` 会 ImportError。
- 接手怎么做：① 先清那两处（vec 换成插 HERE），拿真入口验：`python vec.py` 能起、`import vec` 能过；② 再按 `vec → shadow → pool` 一只一只搬，咬点就五处（pool 调 vec、pool 调 shadow、shadow 调 vec，都在函数里按名字 import；外面 hybrid/rerank/route/vec_eval 各改一行）；③ 每搬一份量四把尺（清单／check-layer1／写轴测试／真入口跑一次），绿了再下一份；④ 别忘「一次只动一份」和「不留转发壳、不新增插路径」。

"""
p2 = os.path.join(W, "记忆", "接力.md")
旧 = io.open(p2, encoding="utf-8").read()
if "## 压缩交接 — 2026-11-13 00:05" not in 旧:
    io.open(p2, "w", encoding="utf-8", newline="").write(块 + 旧)
    print("接力：插了一块，文件 %d 字节" % os.path.getsize(p2))
else:
    print("接力：已经有这一块，跳过")
