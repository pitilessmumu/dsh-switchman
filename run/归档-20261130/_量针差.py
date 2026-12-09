import json,os,glob
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
pins={}
p=os.path.join(root,'.dsh-switchman','sandbox-v3','state','针单.jsonl')
if os.path.exists(p):
    for line in open(p,encoding='utf-8'):
        line=line.strip()
        if not line: continue
        try: d=json.loads(line)
        except Exception: continue
        k=d.get('天') or '?'
        pins[k]=pins.get(k,0)+1
rows=[]
for d in sorted(glob.glob(os.path.join(root,'记忆','2026-11-*'))):
    day=os.path.basename(d)
    pages=len([x for x in os.listdir(d) if os.path.isdir(os.path.join(d,x))])
    rows.append((day,pages,pins.get(day,0)))
for day,pg,n in rows:
    print('%s 页%2d 针%2d %+d' % (day[5:],pg,n,n-pg))
tp=sum(r[1] for r in rows); tn=sum(r[2] for r in rows)
print('合计 页=%d 针=%d 差=%+d' % (tp,tn,tn-tp))
print('针单总行', sum(pins.values()))
