import io

p = r".dsh-switchman\v3\run\main\main.py"
行们 = io.open(p, encoding="utf-8").read().split("\n")

i = next(k for k, l in enumerate(行们) if l == "    if 段们:")
j = next(k for k in range(i + 1, len(行们)) if 行们[k].startswith('    elif not 重.get("话"):'))
插入 = [
    "        # 2026-11-30（任务清单第 60 条 ①·出口并列）：命中不只一条、又落在别的日子时，不许",
    "        # 只报最像的那一条。他问「那个东西」时句子里没有时间词，柜里同格的旧针平铺着比，",
    "        # 分高的常是更早、聊得更透的那一次（他说过「我前天聊某个东西，你找到 10 月 1 号的」）。",
    "        # 这里只把「别的日子那几次」也摆出来，不动打分、不动索引——候选不是结论。",
    "        别日, 见 = [], {str(头.get(\"day\") or \"\")}",
    "        for s in 段们[1:]:",
    "            if s.get(\"neighbor\"):",
    "                continue                      # 邻段是同一段上下句，不算「另一次」",
    "            d = str(s.get(\"day\") or \"\")",
    "            if not d or d in 见:",
    "                continue",
    "            见.add(d)",
    "            别日.append(s)",
    "            if len(别日) >= 2:",
    "                break",
    "        for s in 别日:",
    "            行.append(\"　　还有 %s 那次：%.2f  %s  %s\"",
    "                     % (s.get(\"day\") or \"?\", float(s.get(\"score\") or 0),",
    "                        s.get(\"anchor\") or \"?\",",
    "                        (s.get(\"text\") or \"\").replace(\"\\n\", \" \")[:60]))",
    "        if 别日:",
    "            行.append(\"　　（不止一次：要最近那次还是要更早那次，你说一声，我再往深里捞）\")",
]
行们[j:j] = 插入
io.open(p, "w", encoding="utf-8", newline="\n").write("\n".join(行们))
print("插在第 %d 行前（if 段们 起于 %d）" % (j + 1, i + 1))
