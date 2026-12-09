"""把针单里三条认不上的「段」改成页起点（段键旧了，认到的是第一拍，不是段头）。

只动这三行的「段」一格：2026-11-30 的 01:13 → 23:44、08:04 → 07:54、10:45 → 10:40。
改前先备份整份针单。"""
import io, json, os, shutil, sys, datetime

根 = os.getcwd()
单 = os.path.join(根, ".dsh-switchman", "sandbox-v3", "state", "针单.jsonl")
改法 = {"01:13": "23:44", "08:04": "07:54", "10:45": "10:40"}

备 = os.path.join(根, ".dsh-switchman", "backups",
                  "针单-改段键前-%s.jsonl" % datetime.datetime.now().strftime("%Y%m%d-%H%M%S"))
shutil.copy2(单, 备)
print("备份:", 备)

行们 = []
改了几条 = 0
with io.open(单, encoding="utf-8") as f:
    for 行 in f:
        if not 行.strip():
            continue
        try:
            条 = json.loads(行)
        except ValueError:
            print("坏行原样留着:", 行.strip()[:80])
            行们.append(行)
            continue
        if 条.get("天") == "2026-11-30" and str(条.get("段")) in 改法 and "--落" in sys.argv:
            旧 = 条["段"]
            条["段"] = 改法[旧]
            改了几条 += 1
            print("改: %s → %s" % (旧, 条["段"]))
        if 条.get("天") == "2026-11-30" and str(条.get("段")) in 改法:
            print("待改: %s → %s（干跑）" % (条.get("段"), 改法[str(条.get("段"))]))
        行们.append(json.dumps(条, ensure_ascii=False) + "\n")

if "--落" in sys.argv:
    with io.open(单, "w", encoding="utf-8", newline="\n") as f:
        f.writelines(行们)
    print("写回，改了 %d 行" % 改了几条)
else:
    print("干跑，没写回")
