import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
from 共用.册 import 找相关, 切词, 存储, 语义
from 模块 import 量具

问们 = {
    "中文结构": "聊过中文结构 不止一次 还记得吗",
    "任务清单": "任务清单跟 deepseek 上面那个蓝色任务清单 是一个东西吗",
    "四层": "翻旧账的检索 分几层 门槛多少",
    "一格": "一条线装不进任何一格 后来找到形状没",
    "外审分工": "两个外面挑毛病的 一个看全部代码 一个只能出题 分工",
}
锚们 = {"中文结构": "aef2fa70-2642", "任务清单": "2f86d109-031", "四层": "aef2fa70-1881",
        "一格": "aef2fa70-2409", "外审分工": "aef2fa70-1427"}
锚表 = 量具._锚表()

print("RE_记忆指向:", 找相关.RE_记忆指向.pattern[:120])
_, df = 存储.vocab()
for 名, q in 问们.items():
    词们 = [(w, df.get(w)) for w in 切词.terms(q)]
    有字面 = any(len(str(w)) >= 2 and not 切词.is_func_word(str(w)) and 词 for w, 词 in 词们)
    门 = 找相关._是记忆问(q)
    r = 找相关.search(q, k=6)
    段们 = r.get("segs") or []
    分, 话 = 量具._段分(锚们[名], 锚表, 段们)
    print("\n==", 名, "｜门:", 门, "｜有字面词:", 有字面, "｜route:", r.get("route"), "｜段:", len(段们), "｜段分:", 分, 话)
    print("   切词:", [w for w, 词 in 词们 if 词][:8])
    print("   前四:", [(s.get("anchor"), round(float(s.get("rank") or 0), 3)) for s in 段们[:4]])
