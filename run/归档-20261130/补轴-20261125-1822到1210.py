# 补 2026-11-24 18:22:39 → 2026-11-25 12:10:11 这一段（老壳 aef2fa70）的轴，
# 三栏用老壳 12:25 回话里的草稿，停在哪由新壳补。走补轴正门，闸不该过就出申请单。
import subprocess, sys

PY = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\voice\.venv\Scripts\python.exe"
RUN = r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\v3\run"
MAIN = r"main\main.py"

DAY = "2026-11-24"
START = "18:24:02"
END = "2026-11-25 12:24:43"
SID = "aef2fa70"

DID = (
    "接着 18:22 压缩前的玻璃线干：玻璃补 22 笔把 11-19/21/22/23 四天整绿（180 笔，sha256 FCB5BB5F…），"
    "11-10～17 八天按「11-18 整段重排未记账」标黄；对账加「暗差」计数并核完 55 处（13 同段改号/换措辞、"
    "37 重切段硬配对、2 断段桩、3 两稿各写一面，无一条内容改错）；回档修五处口径（像轴行认带日期/子类号、"
    "去号认子类号、插入行按日期排序、轴行头样子认子类号、重算段数只数主体行）＋新增非轴闸＋新增「只回轴」模式"
    "（盘上非轴块逐字保留、只换轴行、段数行按主体行重算，自测 57→69），11-19/21/22 临时副本演练 no-op 正确；"
    "点头页 43/60 按 11-23 判卷链退场、日审改口径标过期作废，5 改指新验件挂落针链，73 补 52 号「等你点头」后自检退 0；"
    "57 的旧码 261 件挪进 backups，`收口 --只 备用金` 退 0；尺子统一吃 BOM（四把改 utf-8-sig、读不了的点名），"
    "扫虚段测试接线块删掉改包内导入、85 号白名单清零；宿主 context-watch.js 立唯一门 swCall（10 处起进程收成一处、"
    "交接-钟拍不再写死路径、node --check 过、门一条 --起进程 退 0、复审总判可重启无必改）；尺五无验件清零"
    "（41/42/80 做成真验件、45 弱验件）。今早 12:10 宿主崩在 4G JS 堆，最可能是整份读回这个 235MB 会话。"
)

CHAT = (
    "木木点头「只回轴、保住欠账块」这条；他明确说检索这一块先别动——他后来又跟 WB 聊过，有 5 份文件还没给我看，"
    "我们很多没推；他提醒我「第四条（收卷/卷子/候选池那些）得想想有没有被我们掀翻的」，核下来 43、60 整条作废、"
    "5 半条作废（11-23 判卷链退场、日审 11-23 19:18 改只审当天）；游戏那边玩了久会卡，查出来像声音/资源慢漏"
    "（OpenAL 20:55 起刷了一万八千条分配不到通道）加 8G 堆偏紧，等他回来再动。"
)

STOP = (
    "停在 2026-11-25 12:10:11 宿主崩（4G JS 堆）。木木 12:11 发崩溃截图，老壳读了崩溃日志、12:13 在"
    "接力顶部写了换壳交接块、现场补了今早时间线，之后这个壳弃用，换到裸壳 3954db17。"
)

args = [PY, MAIN, "补轴", DAY, START, END, SID, DID, CHAT, STOP]
p = subprocess.run(args, cwd=RUN, capture_output=True, text=True,
                   encoding="utf-8", errors="replace")
out = "rc=%d\n%s\n" % (p.returncode, (p.stdout or "").strip())
if p.stderr and p.stderr.strip():
    out += "--- stderr ---\n" + p.stderr.strip()
open(r"C:\Users\user\Documents\deepseek-harness\default-workspace\.dsh-switchman\work\补轴-输出-20261125.txt",
     "w", encoding="utf-8").write(out)
print("done rc=%d" % p.returncode)





