# -*- coding: utf-8 -*-
"""重排老天：把 <天>-新轴.md 里一条一条拿去走「补轴」新路（天 + 段号 + 三栏）。

用法：_重排老天.py <天> [段号] [--干]
不给段号就整份走；给 --干 才真落盘，不然只把要跑的命令打出来。
"""
import io
import os
import subprocess
import sys

w = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
py = r"C:\Users\user\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"
main = os.path.join(w, ".dsh-switchman", "v3", "run", "main", "main.py")


def 读行(天):
    路 = os.path.join(w, ".dsh-switchman", "轴-重做", "%s-新轴.md" % 天)
    if not os.path.exists(路):
        raise SystemExit("没有备料：%s" % 路)
    出 = []
    for 行 in io.open(路, encoding="utf-8").read().splitlines():
        if not 行.startswith("- "):
            continue
        体 = 行[2:].strip()
        号 = 体.split(None, 1)[0] if 体 else ""
        if not 号 or len(号) > 3:
            continue
        三栏 = 体[len(号):].strip()
        出.append((号, 三栏))
    return 出


def 拆两栏(文):
    """「做了什么：…｜聊了什么：…」拆成两截；拆不开回 (None, None)。"""
    if "｜" not in 文:
        return None, None
    左, 右 = 文.split("｜", 1)
    for 头 in ("做了什么：", "做了什么:"):
        if 左.startswith(头):
            左 = 左[len(头):]
            break
    for 头 in ("聊了什么：", "聊了什么:"):
        if 右.startswith(头):
            右 = 右[len(头):]
            break
    return 左.strip(), 右.strip()


def 主(参):
    如果 = [a for a in 参 if not a.startswith("--")]
    干 = "--干" in 参
    天 = 如果[0] if 如果 else ""
    只 = 如果[1] if len(如果) > 1 else ""
    if not 天:
        raise SystemExit("用法：_重排老天.py <天> [段号] [--干]")
    行们 = 读行(天)
    if 只:
        行们 = [x for x in 行们 if x[0] == 只]
        if not 行们:
            raise SystemExit("新轴里没有 %s 这一条" % 只)
    print("%s：%d 条要走" % (天, len(行们)), flush=True)
    for 号, 三栏 in 行们:
        if not 干:
            print("  会跑 %s %s %s…" % (号, 三栏[:40], "（%d 字）" % len(三栏)), flush=True)
            continue
        做, 聊 = 拆两栏(三栏)
        if 做 is None:
            print("  %s 拆不开，跳过" % 号, flush=True)
            continue
        r = subprocess.run([py, main, "补轴", 天, 号, 做, 聊, "—"],
                           capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        出 = ((r.stdout or "") + (r.stderr or "")).strip().replace("\n", " ")[:220]
        print("  %s 退 %d  %s" % (号, r.returncode, 出), flush=True)


if __name__ == "__main__":
    主(sys.argv[1:])
