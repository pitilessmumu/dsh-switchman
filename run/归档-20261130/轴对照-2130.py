# -*- coding: utf-8 -*-
"""轴入口对照：同一份夹具，老脚本跑一遍、新路子（main 写轴 ...）跑一遍，比话、比盘。

用法：python 轴对照-2130.py <子命令> [--start 20:44:23]
判：退出码一样、打印一样、夹具树里每个文件的哈希都一样，才算搬对了。
"""
import hashlib
import os
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
PY = open(os.path.join(ROOT, ".dsh-switchman", "memory", "python-path.txt"), encoding="utf-8").read().strip()
老 = os.path.join(ROOT, ".dsh-switchman", "run", "axis-at-compact.py")
新 = os.path.join(ROOT, ".dsh-switchman", "v3", "run", "main", "main.py")
夹具 = os.path.join(os.environ.get("TEMP", ROOT), "axis-fixture-%d" % os.getpid())

要拷 = [
    (".dsh-switchman/axis-work", ".dsh-switchman/axis-work"),
    (".dsh-switchman/state", ".dsh-switchman/state"),
    (".dsh-switchman/axis", ".dsh-switchman/axis"),
    ("记忆/轴", "记忆/轴"),
    ("记忆/轴.md", "记忆/轴.md"),
]


def 清(路):
    """删夹具目录：拷过来的东西可能带只读属性，先松开再删。"""
    if not os.path.isdir(路):
        return

    def 松(fn, p, _exc):
        try:
            os.chmod(p, 0o700)
            fn(p)
        except OSError:
            pass

    shutil.rmtree(路, onerror=松)


def 建夹具():
    清(夹具)
    for src, rel in 要拷:
        s = os.path.join(ROOT, *src.split("/"))
        d = os.path.join(夹具, *rel.split("/"))
        if not os.path.exists(s):
            continue
        os.makedirs(os.path.dirname(d), exist_ok=True)
        if os.path.isdir(s):
            shutil.copytree(s, d)
        else:
            os.makedirs(os.path.dirname(d) or 夹具, exist_ok=True)
            shutil.copy2(s, d)


def 树哈希(根):
    行 = []
    # 这两份是追着写的流水账：时间戳、调用者、次数天然不同，比它们等于比时钟，比不出对错。
    跳过 = ("轴运行账.jsonl", "journal.jsonl")
    for 底, _dirs, 文件们 in os.walk(根):
        for f in sorted(文件们):
            if f in 跳过:
                continue
            p = os.path.join(底, f)
            h = hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
            行.append("%s %s" % (os.path.relpath(p, 根).replace("\\", "/"), h))
    return hashlib.sha256("\n".join(sorted(行)).encode("utf-8")).hexdigest()[:16], 行


def 跑(命令):
    p = subprocess.run(命令, cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip()


def main():
    动作 = sys.argv[1] if len(sys.argv) > 1 else "land"
    尾巴 = sys.argv[2:]
    建夹具()
    码1, 出1, 错1 = 跑([PY, 老, 动作, "--cwd", 夹具, "--session", "aef2fa70cd5142b", "--used", "180k"] + 尾巴)
    哈1, 单1 = 树哈希(夹具)
    建夹具()
    码2, 出2, 错2 = 跑([PY, 新, "写轴", 动作, "--cwd", 夹具, "--session", "aef2fa70cd5142b", "--used", "180k"] + 尾巴)
    哈2, 单2 = 树哈希(夹具)
    print("老：码 %s 树 %s" % (码1, 哈1))
    print("新：码 %s 树 %s" % (码2, 哈2))
    print("话一样：%s" % (出1 == 出2))
    if 出1 != 出2:
        print("--- 老说 ---")
        print(出1)
        print("--- 新说 ---")
        print(出2)
    if 错1 or 错2:
        print("stderr 老：%s" % 错1[:200])
        print("stderr 新：%s" % 错2[:200])
    差 = [a for a in 单1 if a not in 单2] + [b for b in 单2 if b not in 单1]
    if 差:
        print("盘上不一样的文件：")
        for x in 差[:12]:
            print("  " + x)
    print("判定：%s" % ("一样" if (码1 == 码2 and 出1 == 出2 and 哈1 == 哈2) else "不一样"))


if __name__ == "__main__":
    main()
