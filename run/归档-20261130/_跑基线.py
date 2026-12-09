# coding: utf-8
"""临时把五个文件换回改前版本，跑 12 题基线，再换回改后版本。

为什么用 Python 写：.ps1 在这个控制台里被按 ANSI 读，中文路径先烂掉。
本脚本只在 tools 里跑，不参与主程序；不做任何 subprocess。
"""
import importlib.util
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
BAK = pathlib.Path(r"E:\家里备份\backups\咀嚼-20261113-0336")
NEW = BAK / "改后"
V3 = HERE.parent / "v3" / "run"

对 = [
    ("main.py", V3 / "main" / "main.py"),
    ("共用-__init__.py", V3 / "共用" / "__init__.py"),
    ("时间片.py", V3 / "共用" / "册" / "时间片.py"),
    ("定位.py", V3 / "共用" / "册" / "定位.py"),
    ("找相关.py", V3 / "共用" / "册" / "找相关.py"),
]


def 存改后():
    NEW.mkdir(parents=True, exist_ok=True)
    for 名, 到 in 对:
        shutil.copyfile(到, NEW / 名)


def 换回旧的():
    for 名, 到 in 对:
        shutil.copyfile(BAK / 名, 到)


def 换回改后():
    for 名, 到 in 对:
        shutil.copyfile(NEW / 名, 到)


def 跑(出路名="咀嚼-基线.json"):
    spec = importlib.util.spec_from_file_location("对账工具", str(HERE / "咀嚼-对账.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.main(["--存", str(HERE / 出路名)])


def main():
    出路名 = sys.argv[1] if len(sys.argv) > 1 else "咀嚼-基线.json"
    存改后()
    try:
        换回旧的()
        码 = 跑(出路名)
    finally:
        换回改后()
    return 码


if __name__ == "__main__":
    sys.exit(main())
