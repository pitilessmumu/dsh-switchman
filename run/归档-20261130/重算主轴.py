# coding: utf-8
"""把 13 天（2026-11-01 ~ 2026-11-13）的时间主轴按「现在轴正本」重算并覆盖。

口径照抄 册\\页.切一天 写主轴那几行，一个字不差：
    轴文本 = 轴原文.replace("\\r\\n","\\n").rstrip("\\n") + "\\n\\n" + 尾
    尾 = "下面 N 个文件夹各是一段，先看这张再决定翻哪段。\\n"
内容跟盘上一样的当天不动（不白改 mtime）；不一样的先抄一份到 E 盘再原子覆盖。
只写 记忆\\<天>\\<天>-时间主轴.md，不碰 记忆\\轴 那份镜像。
"""
import io
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "v3", "run"))

from 共用.册 import 轴 as 轴册, 路径 as 路径册            # noqa: E402

mem = str(路径册.记忆())
BK = r"E:\家里备份\backups\C线尾巴-20261113-0507\主轴-覆盖前"


def 写(路, 文):
    目录 = os.path.dirname(路)
    fd, 临 = tempfile.mkstemp(prefix="." + os.path.basename(路) + ".tmp-", dir=目录)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(文)
            f.flush()
            os.fsync(f.fileno())
        os.replace(临, 路)
    except BaseException:
        try:
            os.remove(临)
        except OSError:
            pass
        raise


改了 = 同 = 缺 = 0
for i in range(1, 14):
    天 = "2026-11-%02d" % i
    果 = 轴册.读轴(天)
    原 = 果["原文"].replace("\r\n", "\n").rstrip("\n")
    尾 = "下面 %d 个文件夹各是一段，先看这张再决定翻哪段。\n" % len(果["段"])
    新 = 原 + "\n\n" + 尾
    路 = os.path.join(mem, 天, "%s-时间主轴.md" % 天)
    旧 = None
    if os.path.isfile(路):
        旧 = io.open(路, encoding="utf-8").read()
    if 旧 == 新:
        同 += 1
        print("%s  一样，不动（%d 字）" % (天, len(新)))
        continue
    if 旧 is not None:
        os.makedirs(BK, exist_ok=True)
        shutil.copy2(路, os.path.join(BK, "%s-时间主轴.md" % 天))
    else:
        缺 += 1
    写(路, 新)
    读回 = io.open(路, encoding="utf-8").read()
    if 读回 != 新:
        raise SystemExit("%s 写完读回不一样，停手" % 天)
    改了 += 1
    print("%s  覆盖了：%d 段，%s 字 → %s 字" % (天, len(果["段"]), len(旧) if 旧 else "-", len(新)))

print("")
print("覆盖 %d 天、本来一样 %d 天、原来没文件 %d 天" % (改了, 同, 缺))
