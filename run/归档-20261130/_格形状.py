import io,json,os,sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.join(ROOT,".dsh-switchman","v3"))
import 抽屉
柜=抽屉.读(抽屉.柜路径())
print("架型",type(柜["架"]).__name__,"格型",type(柜["格"]).__name__)
print(json.dumps(柜["架"],ensure_ascii=False)[:300])
print(json.dumps(柜["格"],ensure_ascii=False)[:800])
