# coding: utf-8
"""把轴本体里剩下那五处直连 issue_label 收进排号（木木 2026-11-28 00:55 收工前这件）。

做法：加一个 _排或老（给不全就退老算法），五处调用点全换它；
断段尾行 多收一个「天」（它原来拿不到天，排号排不了）；_四格发号 从被点名那行抠壳和起。
每一步都断言「这段字符串只出现一次」，对不上就停，不猜着改。
"""
import io
import shutil
import sys
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")

本体 = ".dsh-switchman\\v3\\run\\模块\\写轴\\轴本体.py"
模块 = ".dsh-switchman\\v3\\run\\模块\\写轴\\__init__.py"
戳 = datetime.now().strftime("%Y%m%d-%H%M")
for 路, 名 in ((本体, "轴本体.py"), (模块, "__init__.py")):
    shutil.copy2(路, ".dsh-switchman\\backups\\%s.收五处前-%s.bak" % (名, 戳))
print("备份好了")

源 = io.open(本体, encoding="utf-8").read()

辅助 = '''_领锁 = None
_在领 = {}


def _起秒字(起):
    """起（"HH:MM" 或 "HH:MM:SS"）-> 当天第几秒；认不出回 None（不认识就不排）。"""
    m = __import__("re").match(r"^(\\d{1,2}):(\\d{2})(?::(\\d{2}))?$", str(起 or "").strip())
    if not m:
        return None
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3) or 0)


def _排或老(lines, 天, 壳, 起, 起日=None):
    """能排就排（2026-11-28 木木：排号是发号唯一的门）；天／壳／起 给不全才退老算法。

    给不全的场合是真的没有身份可排——比如给一条老行补号、或者调用方拿不到天。
    """
    秒 = _起秒字(起)
    if 天 and 壳 and 秒 is not None:
        try:
            return 排号(lines, 天, 壳, 秒, 起日 or 天)
        except Exception:  # noqa: BLE001 —— 排队口自己还有兜底；真抛了退老算法
            pass
    return issue_label(lines)'''

改 = [
    (本体, "_领锁 = None\n_在领 = {}", 辅助),
    (本体, "def 断段尾行(start, sid, runs, 已有=None):", "def 断段尾行(start, sid, runs, 已有=None, 天=None):"),
    (本体, "        _lab = issue_label(已有)", "        _lab = _排或老(已有, 天, sid, start)"),
    (本体, "_tail = 断段尾行(start, sid, _runs, seg + raw + [line])",
           "_tail = 断段尾行(start, sid, _runs, seg + raw + [line], 天=day)"),
    (本体, "        _label = issue_label(lines + day_rows)",
           "        _label = _排或老(lines + day_rows, day, sid, start)"),
    (本体, "    label = issue_label(seg + raw)", "    label = _排或老(seg + raw, day, sid, start)"),
    (模块, "    新号 = _发号(行们)",
           "    _m2 = RE_LINE.match(原)\n"
           "    新号 = _发号(行们, 天, (_m2.group(3) if _m2 else None), (_m2.group(1) if _m2 else None))"),
]

for 路, 旧, 新 in 改:
    文 = io.open(路, encoding="utf-8").read()
    次 = 文.count(旧)
    该 = 3 if 旧 == "        _label = issue_label(lines + day_rows)" else 1
    if 次 != 该:
        raise SystemExit("对不上：%r 出现 %d 次（该 %d 次），停手" % (旧[:40], 次, 该))
    文 = 文.replace(旧, 新)
    io.open(路, "w", encoding="utf-8", newline="").write(文)
    print("改好：%s → %s" % (旧.strip()[:40], 新.strip()[:40]))

print("完成")
