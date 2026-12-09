import json, os
q = os.path.join(".dsh-switchman", "state", "任务清单.json")
d = json.load(open(q, encoding="utf-8"))
条 = d["条目"]
print("条数", len(条))
print("末条", json.dumps(条[-1], ensure_ascii=False)[:400])
print("顶层更新于", d.get("更新于"))
