import json, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
d = json.load(io.open(r".dsh-switchman\state\任务清单.json", encoding="utf-8"))
t = d["条们"][53]
print("状态:", t.get("状态"))
print(t.get("内容", ""))
print("备注:", t.get("备注", ""))
