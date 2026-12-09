# -*- coding: utf-8 -*-
"""给考卷每题捞原话候选：只要「木木」说的段（退而求其次「二夏」），带 page_key。"""
import sys, os, sqlite3
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "v3", "run"))
from 共用.册 import 存储

db = sqlite3.connect(str(存储.库路()))
db.row_factory = sqlite3.Row

# (题号, 题面, [特征词])
Q = [
    ("01", "为什么进程活着但钩子收不到事件", ["低完整性", "UIPI", "钩子"]),
    ("02", "会话原文是压缩的怎么解开", ["多帧", "解不", "zstd"]),
    ("03", "桥跑一阵就不动了", ["桥"]),
    ("04", "任务清单和邮箱里那份是同一个文件吗", ["硬链接", "同一个文件"]),
    ("05", "桌面上偶尔闪一下黑窗口", ["命令提示窗口", "一闪而过", "黑窗口"]),
    ("06", "智谱的输出里混进了别的东西", ["混进", "泄漏", "stdout"]),
    ("07", "改完记忆结构怎么知道没搜漏", ["搜漏", "回归", "黑箱", "考卷"]),
    ("08", "记忆里哪几份是不能忘的", ["不能忘", "常设", "接力"]),
    ("09", "换壳完了第一件事干什么", ["换壳", "叫他", "叫人"]),
    ("10", "电池坏了怎么办", ["电池"]),
    ("11", "能不能留个本地回退兜底", ["兜底", "回退"]),
    ("12", "记忆索引库用什么存的", ["SQLite", "sqlite", "索引库"]),
    ("13", "木木说重启的时候我得先问什么", ["重启"]),
    ("14", "加新功能之前先干什么", ["轮子"]),
]
for no, q, kws in Q:
    print("\n########## %s %s" % (no, q))
    for kw in kws:
        for kind in ("木木", "二夏"):
            rows = db.execute(
                "SELECT anchor, page_key, time, length(text) n, substr(replace(text,char(10),' '),1,70) t "
                "FROM segments WHERE kind=? AND text LIKE ? AND time < '2026-11-09' "
                "ORDER BY time ASC LIMIT 5", (kind, "%" + kw + "%")).fetchall()
            for r in rows:
                print("  [%s|%s] %s pg=%s %s (%d字) %s" % (kw, kind, r["anchor"], r["page_key"],
                                                          r["time"], r["n"], r["t"]))
db.close()
