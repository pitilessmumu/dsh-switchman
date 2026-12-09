# 看段表现算：11-25 / 11-24 这两天里有哪几段、起止/壳/归属天/号源是什么
import sys, json

RUN = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run"
OUT = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\work\段表-诊断-20261125.txt"
sys.path.insert(0, RUN)
import 共用  # noqa: E402

lines = []
for day in ("2026-11-24", "2026-11-25"):
    try:
        rows0 = 共用.段表.表(天=day) or []
    except Exception as e:
        rows0 = []
    lines.append("=== 对外表 %s：%d 段 ===" % (day, len(rows0)))
    for r in rows0:
        lines.append(json.dumps({"壳": r.get("壳"), "起": r.get("起"), "止": r.get("止"), "真末": r.get("真末"), "归属天": r.get("归属天"), "号源": r.get("号源"), "目录": r.get("目录")}, ensure_ascii=False))
    try:
        rows = 共用.段表.日志表(天=day) or []
    except Exception as e:
        lines.append("%s 读挂了：%s: %s" % (day, type(e).__name__, e))
        continue
    lines.append("=== 日志表 %s：%d 段 ===" % (day, len(rows)))
    for r in rows:
        lines.append(json.dumps({
            "壳": r.get("壳"), "起": r.get("起"), "止": r.get("止"), "真末": r.get("真末"),
            "归属天": r.get("归属天"), "号源": r.get("号源"), "目录": r.get("目录"),
        }, ensure_ascii=False))
open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print("done")


