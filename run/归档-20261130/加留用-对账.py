import io, json
p = r".dsh-switchman\state\注册口留用.json"
d = json.load(io.open(p, encoding="utf-8"))
d["对账"] = ("日审第二件（晃抽屉）的注册名，登记口给它开着却没人走：门 v3\\日审三件.py 是按 "
            "run.* 导入的，顶层 模块 不可见，摸不到这个口；模块里直调 对账.算 是现行做法。"
            "留作人工口令，等哪天把门的导入根换成 模块.* 再收（2026-11-30 第 10 条查出来的）")
io.open(p, "w", encoding="utf-8", newline="\n").write(
    json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
print("留用名单现在 %d 条" % len(d))
