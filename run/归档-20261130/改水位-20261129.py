# 改 dsh-switchman 上下文水位：把硬档从 400000 挪到 470000（离 500000 上限只留 3 万）
# 走插件自己的 POST /api/dsh-switchman/config（等同设置页点保存，热生效、会落进 cordis.patch.yml）
# 用法：python 改水位-20261129.py           只看
#       python 改水位-20261129.py --干 --硬 470000   干跑：打印要写什么，不提交
#       python 改水位-20261129.py --硬 470000        真写
import json
import sys
import urllib.request

BASE = "http://127.0.0.1:60795/api/dsh-switchman/config"


def get():
    with urllib.request.urlopen(BASE, timeout=20) as r:
        return json.load(r)


def post(body):
    data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(BASE, data=data, method="POST",
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    argv = sys.argv[1:]
    dry = "--干" in argv
    hard = None
    if "--硬" in argv:
        hard = float(argv[argv.index("--硬") + 1])
    before = get()
    v = before["values"]
    print("现在 软/硬/力: %s / %s / %s  预留 %s" % (
        v.get("wmSoftTokens"), v.get("wmHardTokens"), v.get("wmForceTokens"),
        v.get("wmReserveTokens", "(不在快照里)")))
    print("生效的压缩线 force-预留 = %s" % (v["wmForceTokens"] - v.get("wmReserveTokens", 0)))
    if "--键" in argv:
        print("快照字段：", ", ".join(sorted(v.keys())))
    if hard is None:
        return 0
    want = dict(v)
    want["wmHardTokens"] = hard
    if dry:
        print("干跑：会把 硬档 写成 %s，其余原样回写" % hard)
        return 0
    res = post({"expected": before["values"], "values": want})
    after = res["values"]
    print("写完 软/硬/力: %s / %s / %s" % (
        after["wmSoftTokens"], after["wmHardTokens"], after["wmForceTokens"]))
    ok = float(after["wmHardTokens"]) == hard
    print("核对：硬档 %s" % ("对上" if ok else "没对上"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
