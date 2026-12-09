# 等自动重建跑完，报一句（2026-11-27 20:3x）。只读，不动任何东西。
import json, pathlib, sys, time

状态 = pathlib.Path('.dsh-switchman/sandbox-v3/state/自动重建.json')
锁 = pathlib.Path('.dsh-switchman/sandbox-v3/state/.auto-rebuild.lock')
上限 = time.time() + 20 * 60
while time.time() < 上限:
    if not 锁.exists():
        j = json.loads(状态.read_text(encoding='utf-8'))
        print("重建收场：%s（码 %s，用时 %ss）" % (j.get('上次果'), j.get('上次码'), j.get('用时秒')))
        print("分步：%s" % j.get('上次步'))
        sys.exit(0 if j.get('上次果') == '成' else 1)
    time.sleep(20)
print("等了 20 分钟锁还在：%s" % 锁.read_text(encoding='utf-8').strip())
sys.exit(1)
