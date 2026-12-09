# -*- coding: utf-8 -*-
"""往 现场.md 追：找相关搬完。"""
import os

P = r"C:\Users\user\Documents\deepseek-harness\default-workspace\记忆\现场.md"
块 = """

### 01:23-01:31（hybrid 搬成 找相关，B 堆的检索线整条进册）

子代理 2d0cae85 干的：`hybrid.py`（882 行）整形成 `册\\找相关.py`（867 行），根上只留 11 行转导壳。
清掉的东西：19 处 stderr print（任务里我写 16，实测 19，它自己查出来的）全改成带回
`res["跳过"] = [{"步","错"}]`，文案一字没改；删了 `sys.path.insert(0, HERE)`；
`import 鸣铃` 改成 `search(q, k=…, 响铃=None)` 由调用方传；懒加载挪到顶层。

对账 15 问逐键 0 处不同（含 bells，`跳过` 是新表不算）；覆盖真命中 / 安静 / 负向 / 时间轴 /
计数问 / 认格类 / 库外 / `--关`。册件 ast 扫：import config 0、from run. 0、print 0、sys.exit 0、
顶层干活 0。懒加载证明：import 0.198 秒，onnxruntime 没进 sys.modules，第一条真问仍走重排
（首条 0.9195 / 0.9679 跟改前一致）。四把尺：37 个名字、33 条全过、写轴 0、注入退 0。

两处行为变化得记住：①响铃现在要调用方传，不传就没有排异提示——v3 里只有 quiz 和 check-layer1
调这一层，两个量具都不传，所以量具上那句提示没了；②`时间片 / 定位 / 推翻 / 外呼` 还各有各的
stderr 写法，「册只 return」在整条链上还差这几处（时间片是明令不许动的）。

命令行也接上了：`main.py 找相关 "问题" [--宽 8] [--关] [--json]`。
"""

with open(P, "a", encoding="utf-8", newline="\n") as f:
    f.write(块)
print("已追加", len(块), "字；现场.md 现在", os.path.getsize(P))
