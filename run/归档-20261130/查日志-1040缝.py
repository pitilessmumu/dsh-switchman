import sys, io, json, datetime
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
import zstandard as zstd

路 = r"C:\Users\user\.dsh\sessions\--C-Users-user-Documents-deepseek-harness-default-workspace--\session-<uuid>\session.v4.jsonl.zstd"
TZ = datetime.timezone(datetime.timedelta(hours=8))
窗起 = datetime.datetime(2026, 11, 30, 10, 39, 30, tzinfo=TZ).timestamp() * 1000
窗止 = datetime.datetime(2026, 11, 30, 10, 41, 30, tzinfo=TZ).timestamp() * 1000

def 钟(毫):
    return datetime.datetime.fromtimestamp(毫 / 1000, TZ).strftime("%H:%M:%S.%f")[:-3]

def 头(s, n=100):
    s = " ".join(str(s).split())
    return s[:n]

条 = 0
with open(路, "rb") as fh, zstd.ZstdDecompressor().stream_reader(fh) as rd:
    for 行 in io.TextIOWrapper(rd, encoding="utf-8", errors="replace"):
        行 = 行.strip()
        if not 行:
            continue
        try:
            o = json.loads(行)
        except Exception:
            continue
        t = o.get("time")
        if not isinstance(t, (int, float)) or not (窗起 <= t <= 窗止):
            continue
        条 += 1
        typ = o.get("type") or o.get("kind") or "?"
        pay = o.get("payload") or o
        文 = ""
        if isinstance(pay, dict):
            for k in ("text", "content", "message", "body", "summary"):
                v = pay.get(k)
                if isinstance(v, str) and v.strip():
                    文 = v
                    break
                if isinstance(v, list):
                    文 = json.dumps(v, ensure_ascii=False)
                    break
            if not 文:
                文 = json.dumps({k: v for k, v in pay.items() if k in ("name", "type", "role", "reason")}, ensure_ascii=False)
        elif isinstance(pay, str):
            文 = pay
        print("%s seq=%s turn=%s step=%s %s | %s" % (
            钟(t), o.get("seq"), o.get("turn"), o.get("step"), typ, 头(文, 120)))
print("窗口内共 %d 条" % 条)
