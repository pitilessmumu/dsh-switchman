"""看一眼注入层眼里的接力：前五节的标题、字数、有没有「注入」两字。只读，不改任何东西。"""
from pathlib import Path
import sys

MEM = Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace\记忆")


def sections(path):
    out, cur, buf = [], "", []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("## "):
            if cur:
                out.append((cur, "\n".join(buf).strip()))
            cur, buf = line[3:].strip(), []
        elif cur:
            buf.append(line)
    if cur:
        out.append((cur, "\n".join(buf).strip()))
    return out


secs = sections(MEM / "接力.md")
print("接力总节数：", len(secs))
for i, (t, b) in enumerate(secs[:5]):
    print(i, "|", t[:50], "|", len(b), "字 | 含注入:", "注入" in b)
print("---")
print("头一节正文前 120 字：", secs[0][1][:120].replace("\n", " "))

# 顺带核一下 05:33 那块到底在不在
hit = [t for t, _ in secs if "05:33" in t]
print("含 05:33 的节：", hit)
