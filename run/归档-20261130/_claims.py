import io,json,collections
j=json.load(io.open('.dsh-switchman/sandbox-v3/fixtures/2026-11-04.判断.json',encoding='utf-8-sig'))
裁={}
for x in j.get('摘针',[]):
    for g in (x.get('格') or []):
        if isinstance(g,list): 裁.setdefault(tuple(g),[]).append(x.get('段'))
claims=collections.defaultdict(list)
for p in j['针单']:
    for g in p['格']:
        claims[tuple(g)].append(p['段'])
单=[(g,v) for g,v in claims.items() if len(v)==1]
print('段数',len(j['针单']),'落针',sum(1 for p in j['针单'] if p['格']),'针眼',sum(len(p['格']) for p in j['针单']))
print('只被一段认领的格',len(单))
for g,v in sorted(单): print(' ',g,v)
print('--- 2.11 被谁认领 ---', claims.get((2,11)))
