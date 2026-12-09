# -*- coding: utf-8 -*-
import io

p = r'C:\Users\user\Documents\deepseek-harness\default-workspace\记忆\现场.md'

add = """
## 00:28-00:35 · 候选池、打分、扩问、推翻、计数问 五份搬进册

按 B 堆顺序一份一份搬：pool→候选池、rerank→打分、qexpand→扩问、supersede→推翻、countq→计数问。清单 26 → 31 个名字，v3 根 32 → 27 份 .py，册里 21 → 26 份。每份搬完都跑四把尺（清单退 0、考卷 33 全过、写轴 0 条、真入口一次），最后一轮注入退 0、正文 30 行。候选池搬前搬后同一句话的答案是 8 候选 / 字面 8 / 语义最高 0.678，逐字相同；打分对「球跑一阵就不动了」那条正例给 0.9966。

改法上走了两条路：小的手写（候选池、扩问），大的用脚本搬（推翻 376 行、计数问 167 行）——脚本只替换 import 和取路径那几行，搬完用 AST 比两份的函数集合，确认「只在原文 = 空、同名不同内容 = 只有改了路径的那几个」。推翻那份顺带修掉一个隐患：它原来是 REGISTRY = HERE / supersede.json，照搬进册就会去册目录里找表、找不到就当「没有推翻」静默放行——现在登记表位置进了路径册（新增 推翻表），库认 DB_INDEX。扩问原来 import config 拿 WS 拼 记忆\\抽屉.md，也改成问路径册（新增 抽屉）。

check-layer1 有三处跟着改：qexpand/countq/rerank 三个 import 改成从册里拿，「四处收口」那段源码检查改成读册里的新文件名。

咬点探明了一件要紧事：hybrid（找相关）搬不动——它懒加载着 route.route / route.route_sect / route.piece、axis.tag、鸣铃.rings 三样根上的东西。也就是说 B 堆最后三份（hybrid、quiz、recall）全压在 route 上，route 不定，它们没法干净地进册。这不是搬顺序问题，是主程序形状问题。

freshness（177 行，带命令行）派子代理搬成 册\\索引新旧.py，那条命令行折成 main 的子命令「查索引」。
"""

with io.open(p, 'a', encoding='utf-8', newline='\n') as f:
    f.write(add)
print('追加完成')
