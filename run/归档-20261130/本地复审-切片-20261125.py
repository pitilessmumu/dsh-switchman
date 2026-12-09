# 本地小模型复审：切片脚本改流式这一刀（规矩：程序崩过必须交本地复审一轮）
import json, urllib.request, sys

SRC = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\run\archive-slice.mjs"
ERR = """node:fs:483
Error: Cannot create a string longer than 0x1fffffe8 characters
    at readFileSync (node:fs:483:20)
    at sliceSession (... archive-slice.mjs:65:17)"""

src = open(SRC, encoding="utf-8-sig").read()
prompt = f"""下面是一个 Node ESM 脚本（归档切片第三步）的全文。它原来在 readFileSync(epath,'utf8').split('\\n')
这一行崩溃，报错原文：

{ERR}

原因：events 里最大的会话文件 697MB，整份读成字符串超过 V8 单字符串上限。我把它改成用
createReadStream + readline 逐行读，sliceSession 变成 async，主循环改 for await。

请你只做一件事：找这次改动可能引入的漏洞——异步/await 漏掉、readline 关闭时机、编码（UTF-8 多字节
被块边界切开）、行尾 CRLF、原本靠一次性读完才成立的假设、--report 分支、退出码。不要重写、不要夸，
只列具体问题，每条给行号。没有就说没有。

脚本全文：
{src}
"""

req = urllib.request.Request(
    "http://127.0.0.1:1234/v1/chat/completions",
    data=json.dumps({
        "model": "qwen3-14b",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
        "max_tokens": 1200,
    }).encode(),
    headers={"Content-Type": "application/json"},
)
try:
    with urllib.request.urlopen(req, timeout=600) as r:
        o = json.load(r)
    print(o["choices"][0]["message"]["content"])
except Exception as e:
    print(f"复审调用失败: {type(e).__name__}: {e}")
