import io, os, shutil, time
ws = r"C:\Users\user\Documents\deepseek-harness\default-workspace"
src = os.path.join(ws, "记忆", "决策索引.md")
抽屉 = os.path.join(ws, ".dsh-switchman", "sandbox-v3", "抽屉", "推翻的东西", "V2 的决策索引")
os.makedirs(抽屉, exist_ok=True)
dst = os.path.join(抽屉, "决策索引-V2时期-20261113.md")
# 先备份原件
bak = r"E:\家里备份\backups\决策索引-V2-改前-20261113-0311.md"
os.makedirs(os.path.dirname(bak), exist_ok=True)
shutil.copy2(src, bak)
正文 = io.open(src, encoding="utf-8").read()
头 = """<!-- 归档说明：这是 V2 时期从 V2 代码扫出来的决策表。表里的路径还是 `.dsh-switchman\\memory\\...`，
     那个目录早就没有代码了。2026-11-13 03:11 归档，原因：V3 要现扫自己的代码出表，不许拿它当源头。
     留着只为回头看 V2 当时是怎么想的，它不参与检索、不进索引。 -->

"""
io.open(dst, "w", encoding="utf-8").write(头 + 正文)
os.remove(src)
print("归档到:", dst)
print("字节:", os.path.getsize(dst), "备份:", bak)
