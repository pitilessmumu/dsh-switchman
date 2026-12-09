import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 切问

表 = 切问.词表()
print("词表:", len(表), "个词；头十个:", list(表)[:10])

题 = ("你还记不记得，有一阵子我睡着以后你自己偷偷开新会话接着干，后来我把这权力收回来了，"
      "说别背着我换。现在到多少字才提醒我、到哪条线才动手，我记不清了。")
r = 切问.切(题)
print("\n切了:", r["切了"])
print("问句:", r["问句们"])
print("实词:", r["实词"])
print("查询:", r["查询"])

短 = 切问.切("换壳怎么弄")
print("\n短问 切了:", 短["切了"], "｜查询:", 短["查询"])
