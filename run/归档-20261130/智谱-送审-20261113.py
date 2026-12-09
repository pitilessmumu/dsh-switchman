# -*- coding: utf-8 -*-
"""把一段送审稿推给智谱，请求体与回复原文都落盘。

用法（任意 cwd）：
  voice\\.venv\\Scripts\\python.exe tools\\智谱-送审-20261113.py 段1 work\\智谱-手术段-20261113\\源-段1.md

落盘：work\\智谱-手术段-20261113\\<段号>.md（请求体全文＋回复全文＋字数/用时）
失败重试 1 次；仍失败就退 4，并在 <段号>.md 里写清失败原因（不留假记录）。
"""
import io
import sys
import time
from pathlib import Path

WS = Path(r"C:\Users\user\Documents\deepseek-harness\default-workspace")
SW = WS / ".dsh-switchman"
工作 = SW / "work" / "智谱-手术段-20261113"
sys.path.insert(0, str(SW / "memory"))
import route                                              # noqa: E402


def 发(prompt, 超时=900):
    """发一次，返回 (答案, 错误)。route.chat 出错时自己吞异常回 None，所以这里只能看空不空。"""
    try:
        ans = route.chat(prompt, timeout=超时)
    except Exception as e:                                 # noqa: BLE001
        return None, "%s: %s" % (type(e).__name__, e)
    if not ans or not ans.strip():
        return None, "空回答（route.chat 回 None/空串）"
    return ans.strip(), None


def main():
    if len(sys.argv) < 3:
        sys.exit("用法：智谱-送审-20261113.py <段号，如 段1> <源文件路径>")
    段号, 源 = sys.argv[1], Path(sys.argv[2])
    if not 源.is_absolute():
        源 = (WS / 源) if (WS / 源).is_file() else 源
    prompt = 源.read_text(encoding="utf-8")
    字 = len(prompt)
    if 字 > 60000:
        sys.exit("这段 %d 字符，超过 6 万上限，不许推：先拆" % 字)

    头 = "# %s 送审记录\n\n- 推给：智谱（route.MODEL = %s）\n- 时间：%s\n- 源文件：%s\n- 请求体 %d 字符\n" % (
        段号, getattr(route, "MODEL", "?"), time.strftime("%Y-%m-%d %H:%M:%S"), 源.name, 字)

    答, 错 = 发(prompt)
    用时 = None
    t0 = time.time()
    if 答 is None:
        print("第 1 次失败：%s，重试一次" % 错)
        time.sleep(3)
        答, 错 = 发(prompt)
        if 答 is None:
            工作.mkdir(parents=True, exist_ok=True)
            (工作 / ("%s.md" % 段号)).write_text(
                头 + "- 结果：**推失败（两次）**\n- 原因：%s\n\n## 请求体（原文，未发出或发出未回）\n\n```\n%s\n```\n"
                % (错, prompt), encoding="utf-8", newline="\n")
            print("两次都失败：%s（已如实落盘，退出 4）" % 错)
            return 4
    用时 = time.time() - t0

    (工作 / ("%s.md" % 段号)).write_text(
        头 + "- 回复 %d 字符，用时 %.1fs\n\n---\n\n## 请求体（原文）\n\n%s\n\n---\n\n## 回复原文\n\n%s\n"
        % (len(答), 用时, prompt, 答), encoding="utf-8", newline="\n")
    print("成了：回 %d 字符，用时 %.1fs -> %s" % (len(答), 用时, 工作 / ("%s.md" % 段号)))
    print("--- 前 400 字 ---")
    print(答[:400])
    return 0


if __name__ == "__main__":
    sys.exit(main())
