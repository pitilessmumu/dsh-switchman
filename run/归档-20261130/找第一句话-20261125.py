# 找「真正的第一句话」：18:24 之后那一段的第一句人话，以及新壳 3954db17 的第一句
# events 里 ev.time 是 epoch 毫秒；流式逐行读，不整份进内存。
import json, os, io, datetime

EV = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\archive\events"
OUT = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\work\第一句话-20261125.txt"

HUMAN = {"user", "dictation"}
TZ = datetime.timezone(datetime.timedelta(hours=8))


def ms(s):
    return int(datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%S").replace(
        tzinfo=datetime.timezone.utc).timestamp() * 1000)


def fmt(t):
    return datetime.datetime.fromtimestamp(t / 1000, TZ).strftime("%Y-%m-%d %H:%M:%S")


def text_of(blocks):
    if not isinstance(blocks, list):
        return ""
    parts = [b.get("text") for b in blocks
             if isinstance(b, dict) and b.get("type") == "text" and isinstance(b.get("text"), str)]
    return "\n".join(parts).strip()


def scan(sid, lo=None, hi=None, limit=8):
    path = os.path.join(EV, sid + ".jsonl")
    rows = []
    if not os.path.exists(path):
        return [f"（没有 {sid}.jsonl）"]
    lo = ms(lo) if lo else 0
    hi = ms(hi) if hi else 0
    with io.open(path, "r", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if not line.strip():
                continue
            try:
                ev = json.loads(line)
            except Exception:
                continue
            t = ev.get("time") or 0
            if not isinstance(t, int):
                continue
            if lo and t < lo:
                continue
            if hi and t > hi:
                break
            typ = ev.get("type")
            d = ev.get("data") or {}
            if typ == "user/message":
                kind = ((d.get("source") or {}).get("kind")) or "(none)"
                if kind not in HUMAN:
                    continue
                txt = text_of(d.get("content"))
                if not txt:
                    continue
                rows.append((t, "木木", txt))
            elif typ == "assistant/message":
                txt = text_of((d.get("message") or {}).get("content"))
                if not txt:
                    continue
                rows.append((t, "二夏", txt))
            if len(rows) >= limit:
                break
    return rows


lines = []
lines.append("=== aef2fa70：2026-11-24 18:22:39 之后的前 10 条真消息（北京时间） ===")
for t, who, txt in scan("session-<uuid>",
                        "2026-11-24T10:22:39", "2026-11-24T16:00:00", 10):
    lines.append(f"{fmt(t)}  {who}: {txt[:140]}")

lines.append("")
lines.append("=== aef2fa70：今天 11:50 之后的前 6 条 ===")
for t, who, txt in scan("session-<uuid>",
                        "2026-11-25T03:50:00", None, 6):
    lines.append(f"{fmt(t)}  {who}: {txt[:120]}")

lines.append("")
lines.append("=== 3954db17（新壳）：前 6 条 ===")
for t, who, txt in scan("session-<uuid>", None, None, 6):
    lines.append(f"{fmt(t)}  {who}: {txt[:120]}")

io.open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("ok")
