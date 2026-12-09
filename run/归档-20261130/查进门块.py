# coding: utf-8
"""一次性：查这次会话里，注入块里那个只有老 inject.py 才有的小标题，最后一次出现在什么时候。
用来判定重启后插件喊的是 main 还是老脚本。只读，不动任何文件。
"""
import io
import json
import os
import sys

根 = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
sys.path.insert(0, os.path.join(根, ".dsh-switchman", "v3", "run"))
from 模块 import 摘原话  # noqa: E402

路 = 摘原话.找日志("aef2fa70")
import zstandard as zstd  # noqa: E402

老记号 = "必须先去读施工进度"
新记号 = "这壳要接着办的事"
老次 = []
新次 = []
n = 0
with open(路, "rb") as fh:
    with zstd.ZstdDecompressor().stream_reader(fh) as rd:
        for 行 in io.TextIOWrapper(rd, encoding="utf-8", errors="replace"):
            n += 1
            if 老记号 not in 行 and 新记号 not in 行:
                continue
            try:
                条 = json.loads(行)
            except Exception:
                continue
            时 = 条.get("time") or 0
            try:
                import datetime
                时字 = datetime.datetime.fromtimestamp(时 / 1000).strftime("%m-%d %H:%M:%S") if 时 else "?"
            except Exception:
                时字 = "?"
            if 老记号 in 行:
                老次.append((时字, 条.get("type")))
            if 新记号 in 行:
                新次.append((时字, 条.get("type")))

def 只要非工具(们):
    return [x for x in 们 if str(x[1]) == "user/message"]

老真 = 只要非工具(老次)
新真 = 只要非工具(新次)
print("日志：%s（%d 行）" % (路, n))
print("用户消息里 老记号 共 %d 次，最后 5 次：%s" % (len(老真), 老真[-5:]))
print("用户消息里 新记号 共 %d 次，最后 5 次：%s" % (len(新真), 新真[-5:]))


