# coding: utf-8
"""现场降温（2026-11-19 06:31，第五次降）。

只做一件事：把 11-15 ～ 11-18 的流水整段删掉，换成几行结论；
11-19 当天（从 01:42 日审那一节起）原样保留。
删之前整份备份到 .dsh-switchman\backups\。

规矩来源：AGENTS.md「现场.md 怎么降温」——只装今天完整流水和昨天摘要，
超过三天只留一句话；原文引用/命令输出/反复试同一件事的过程一律删。
"""
import os
import shutil
import sys

ws = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
现场 = os.path.join(ws, "记忆", "现场.md")
备 = os.path.join(ws, ".dsh-switchman", "backups", "现场-删前-20261119-0631.md")

保留起点 = "## 01:42 日审：三根都过，但验收闸失灵"

头 = """## 早先的流水收起来了（2026-11-19 06:31 第五次降）

11-15 到 11-18 的整段流水已删，原件备份在 `.dsh-switchman\\backups\\现场-删前-20261119-0631.md`。
下面几行是留下来的结论，细节都在 `记忆\\常设.md`、`记忆\\记忆插件.md`、`记忆\\流程与做法.md`、`记忆\\接力.md`。

- 11-15：取库、语料接上；兜底三轮落成封板；送审稿送出去；C 阶段补齐。
- 11-16：语料断在 11-08 的真因是「抄原文那条链断了」，不是库坏，已接回；考卷的尺子改成四层阶梯＋三档答案；兜底三轮补完。
- 11-17：说法对照表落地（第一批 10 条）；判法改成「四种卷」；抽屉零认格两处代码病修完（通用 1/3、抽屉 1/5、轴 5/5、全量 5/5）；外审格补「当时」；回声修进检索；补 bug 四件，撞见「柜改了针、索引没跟着」；11-17 补了七段。
- 11-18：换壳路补齐（一壳一页）；时间轴一串决定——轴不提供时间、只留两栏、断段已废、段号写一处三处通用、段表立起来（活儿单十三）、切页读段表、钟合一（最后一处「按天」拆掉）；老天重做 11-03/11-17 到十七天全绿；分词器搁着（木木 04:24 定先重做老天）；钩子复审闭合；钟拍的「顶」是那把刀。
- 11-18 下午：分拣尺第一版跑完（60 格 vs 50 格）、抽屉交原话两版没成、WB 递来转述失真那张纸、加注版跑 2/17、木木定「别补 16、别在空模型上加码、接保真口」、保真口第一版挨复审三样真洞改完、今天页切完 16 段 48 页、轴四行补完。
"""


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if not os.path.exists(现场):
        print("找不到现场.md")
        return 1
    原文 = open(现场, encoding="utf-8", newline="").read()
    换行 = "\r\n" if "\r\n" in 原文 else "\n"
    行们 = 原文.splitlines()
    切 = None
    for i, s in enumerate(行们):
        if s.startswith(保留起点):
            切 = i
            break
    if 切 is None:
        print("找不到保留起点：%s" % 保留起点)
        return 2
    print("原文 %d 行 %d 字节；保留起点在第 %d 行；删 %d 行、留 %d 行"
          % (len(行们), len(原文), 切 + 1, 切, len(行们) - 切))
    新 = 头.replace("\r\n", "\n").replace("\n", 换行) + 换行 + 换行.join(行们[切:]) + 换行
    shutil.copyfile(现场, 备)
    with open(现场, "w", encoding="utf-8", newline="") as f:
        f.write(新)
    print("备份 %d 字节 → %s" % (os.path.getsize(备), 备))
    print("新现场 %d 字节 %d 行" % (len(新.encode("utf-8")), 新.count("\n") + 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
