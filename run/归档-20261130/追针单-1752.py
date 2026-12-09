import io, json, os

单 = r".dsh-switchman\sandbox-v3\state\针单.jsonl"
条 = {"天": "2026-11-30", "段": "10:45", "格们": ["2.21"], "名": "", "说法": "",
      "轮": None, "写于": "2026-11-30 17:51:00"}
旧 = io.open(单, encoding="utf-8").read() if os.path.isfile(单) else ""
末 = "" if not 旧 or 旧.endswith("\n") else "\n"
io.open(单, "w", encoding="utf-8", newline="\n").write(旧 + 末 + json.dumps(条, ensure_ascii=False) + "\n")
print("针单追加：", json.dumps(条, ensure_ascii=False))
