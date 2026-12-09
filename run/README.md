# 这一间只剩七件

2026-11-14 03:22 V2 下架：原来这一层放着 V2 的整套生产代码（1470 个文件），
搬到了 `..\run-已下架-20261114\`，E 盘另有一份备份
`E:\家里备份\backups\run-已下架-20261114\`。

留在这里的只有换壳进门那一套，一件不多：

- `shell-check.py`　换壳自检：①首条消息首行有没有日期 ②会话标题有没有同一个日期
  ③注入块多少字；顺手跑 ⑦归档四步链。
- `unpack-session.js`　把 DSH 的 zstd 会话逐帧解开（shell-check ①要用）。
- `archive-run.mjs` / `archive-session.mjs` / `archive-unpack.mjs` / `archive-slice.mjs`
  / `archive-ingest.mjs`　归档四步链：照字节 → 解 → 切 → 包书挡。

跑法没变：`python .dsh-switchman\run\shell-check.py [会话号前缀]`，三项全过退 0。

这里**不是** V2 还在跑的意思：生产入口是 `..\v3\run\main\main.py`，
册是 `..\v3\run\共用\`。这一间是宿主的**管子**，不是 V3 的代码，
所以不搬进 v3（v3 里没有第二个 shell-check，也不许有第二个）。
