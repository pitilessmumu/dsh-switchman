# coding: utf-8
import os, json, glob

p = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\archive\chunks\session-<uuid>.jsonl"
out = []
for line in open(p, encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    try:
        o = json.loads(line)
    except Exception:
        continue
    s = o.get("text") or ""
    i = s.find("【这壳要接着办的事】")
    if 0 <= i < 200 and len(s) > 600:
        out.append((o.get("at") or o.get("day") or "?", len(s), i, s))
out.sort(key=lambda x: x[0])
print("n", len(out))
for at, ln, i, s in out[-8:]:
    print(at, "len", ln, "mark@", i, "| head", s[:70].replace("\n", " "))
if out:
    print("\n===== 最后一份 =====")
    print(out[-1][3][:3000])
