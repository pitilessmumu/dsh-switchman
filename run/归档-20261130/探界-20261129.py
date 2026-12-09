import sys, json
sys.path.insert(0, r".dsh-switchman\v3"); sys.path.insert(0, r".dsh-switchman\v3\run")
from 共用.册 import 段表
界 = list(段表.界们("3954db17"))
print("条数", len(界))
print(json.dumps(界, ensure_ascii=False, default=str)[:700])
