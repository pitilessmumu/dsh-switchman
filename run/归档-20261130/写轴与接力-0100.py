# -*- coding: utf-8 -*-
import io

base = r'C:\Users\user\Documents\deepseek-harness\default-workspace'

# ① 轴：整行重写（起点 00:28:15 那一行，不新增第二行）
ax = base + r'\.dsh-switchman\axis-work\segments\2026-11-13.md'
line = ("- B 00:28:15-01:00 [aef2fa70] B 堆接着搬：候选池、打分、扩问、推翻、计数问五份进册（清单 26→31），"
        "派子代理把 freshness 搬成 索引新旧（31→32，它当场纠了我一处路径对应的错——config.MEM 是沙箱那份柜、不是工作区正本，"
        "新加 记忆柜/记忆轴 两个名字，实测值与老值一字不差）；又派只读侦察把剩下三份摸清：quiz 是量具、recall 是另一套检索实现，"
        "两样都带命令行和 print，进册就是错形状（recall 只要删一行用不到的 import config 就脱根）；hybrid 咬 route 四回，"
        "其中 piece 在 _search_impl 开头、每次检索都走，其余三处是兜底。随后切两刀：axis.tag 搬进 册\\轴标.py（31 行，顺带 册\\键.py），"
        "断掉 册\\存储.py 反向 import 根上 axis 那条已经破了的规矩；route()/route_sect() 连 helper 搬进 册\\定位.py（375 行），"
        "route.py 933→597，piece 一坨一字节没动。证据：四句话改前改后逐键对齐 0 处不同，把外呼换死回话再跑 12 次 prompt 的 sha1 逐条相同、"
        "两份 json 字节级一样；清单 35 个名字、考卷 33 条全过、写轴 0 条、注入 30 行跟改前逐行相同。停在：piece 那 437 行的去向要定"
        "（进册等于把分派器塞进骨头）、hybrid 自己 16 处 stderr print 待改。｜用量：~170k tokens" + "\n")
with io.open(ax, 'w', encoding='utf-8', newline='\n') as f:
    f.write(line)

# ⑤ 接力：顶部插一块三行
rel = base + r'\记忆\接力.md'
block = """## 压缩交接 — 2026-11-13 01:00

- 上一轮干了什么：B 堆一口气搬了八份进册——候选池、打分、扩问、推翻、计数问（手搬 + 脚本搬，脚本搬的都留了 AST 对照）、索引新旧（子代理搬，命令行折进 main 的「查索引」）、打标（axis.tag 31 行，顺带 册\\键.py，断掉存储反向 import 根上 axis 的破规矩）、定位（route()/route_sect() 连 helper 375 行，route.py 933→597）。名字表 26→35，根上 .py 32→24。每份都跑四把尺，最后一轮：清单 35、考卷 33 条全过、写轴 0 条、注入 30 行 2050 字跟改前逐行相同。定位那一刀留了硬证据：四句话改前改后逐键对齐 0 处不同，把外呼换成死回话再跑，12 次外呼的 prompt sha1 逐条相同、两份 json 字节级一样。
- 哪儿没做完、卡在哪：①piece() 那 242 行加 13 个 helper（约 437 行）没搬——它是分派业务（自己定 STRONG/WEAK 三档门槛、自己决定给轴给段还是闭嘴、写五种出口），方向要木木定：进册等于把分派器塞进骨头，不进册 hybrid 就永远有一条边伸向根；②hybrid 自己还有 16 处 print(..., file=sys.stderr) 和一句 sys.path.insert(HERE)，依赖清完也得改成「带回结果」才进得了册；③quiz/recall 是量具不是库，不进册，recall 只要删掉第 32 行那句没用到的 import config 就脱根；④鸣铃 拖 34KB 的 reject.py，hybrid 那边本来就 try/except 允许它坏，可以不搬；⑤route.py 还留着 import config 和 6 处自己 connect(DB)，那是 piece 那坨的根依赖。侦察全文在子代理 acd2bac6 的回报里（会话日志可查），要点已抄进 记忆\\现场.md 的 00:38-01:00 一节。
- 接手怎么做：①先问木木 piece 去向（这是唯一挡路的判断题，别自己拍）；②他若说搬，把 piece 连同 13 个 helper 整块搬进 模块\\（不是册——它是分派业务），route.py 只剩 import 和转调，然后按老办法对齐：四句话改前改后逐键比 + 外呼换死回话比 prompt sha1；③再做 hybrid：16 处 stderr print 改成往返回字典里记，sys.path.insert 删掉，7 处懒加载全部改成册内 import，然后整份搬进 册\\找相关.py 并注册名字「找相关」；④每步都跑四把尺（清单／check-layer1／写轴测试／注入真入口），绿了再下一步；⑤尾巴别忘：键.py 是 key.py 三样的抄本会漂、轴标.py 里 coords/key_coords 与 axis.py 重复、账.py 第 13 行名单还写着 freshness 和 pool 这些老名。

"""
old = io.open(rel, encoding='utf-8').read()
io.open(rel, 'w', encoding='utf-8', newline='\n').write(block + old)
print('轴重写了 1 行；接力顶部插了 1 块')
