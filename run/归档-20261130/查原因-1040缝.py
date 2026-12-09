import sys, io, json, datetime, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
import zstandard as zstd
from 共用.册 import 段表

TZ = datetime.timezone(datetime.timedelta(hours=8))
print("=== 日志表（切页的输入） ===")
for r in 段表.日志表("2026-11-30"):
    print("号=%s 壳=%s 起=%s 止=%s 真末=%s 真末字=%s" % (
        r.get("号"), r.get("壳"), r.get("起字"), r.get("止字"), r.get("真末"), r.get("真末字")))

print("\n=== 页里 10:40 之后的记录 ===")
p = r"记忆\2026-11-30\07.54-10.40\07.54-10.40-对话.md"
for i, l in enumerate(io.open(p, encoding="utf-8").read().splitlines(), 1):
    if "10:40:" in l:
        print("%d: %s" % (i, l[:110]))

print("\n=== 日志 seq 25740-25760 全文 ===")
路 = r"C:\Users\user\.dsh\sessions\--C-Users-user-Documents-deepseek-harness-default-workspace--\session-<uuid>\session.v4.jsonl.zstd"
with open(路, "rb") as fh, zstd.ZstdDecompressor().stream_reader(fh) as rd:
    for line in io.TextIOWrapper(rd, encoding="utf-8", errors="replace"):
        try:
            o = json.loads(line)
        except Exception:
            continue
        s = o.get("seq")
        if not isinstance(s, int) or not (25740 <= s <= 25760):
            continue
        t = datetime.datetime.fromtimestamp(int(o.get("time") or 0) / 1000, TZ).strftime("%H:%M:%S.%f")[:-3]
        typ = o.get("type")
        文 = ""
        d = o.get("data") or {}
        if typ == "assistant/message":
            块 = (d.get("message") or {}).get("content") or []
            文 = " / ".join("%s:%s" % (x.get("type"), (x.get("text") or "")[:60]) for x in 块 if isinstance(x, dict))
        elif typ == "user/message":
            文 = str(d.get("content"))[:100]
        print("seq=%s %s %s | %s" % (s, t, typ, " ".join(文.split())[:160]))
