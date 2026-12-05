import json,sys
from pathlib import Path
def get(d):return json.loads((Path(d)/'results.json').read_text())
a,b,c,e,f=map(get,sys.argv[1:])
a,b,c=[v['results'] for v in (a,b,c)]
assert len(a)==len(b)==9 and len(c)==1 and len(e)==len(f)==6
assert e==f
entry={}
for v in e:
    cues=[p['key'] for t in v['trace'] for p in t['visuals']]
    if v['kind']=='fresh':
        assert ('summon_circle' if v['team']=='ally' else 'summon_circle_red') in cues
    assert 'grave' in cues and not any(t['errors'] for t in v['trace'])
    entry[f"{v['team']} {v['lane']} {v['kind']}"]=len(cues)
rows=[]
for i,(x,y) in enumerate(zip(a,b)):
    tx,ty=x['trace'],y['trace']
    assert len(tx)==len(ty)==64
    assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
    for j,(s,t) in enumerate(zip(tx,ty)):
        keep=lambda v:{k:w for k,w in v.items() if k not in ('basic','shared')}
        assert keep(s)==keep(t),(i,j,[(k,s[k],t[k]) for k in keep(s) if s[k]!=t[k]][:3])
        assert t['errors']==0
    if i==0:assert x==c[0]
    mode=x['mode']; arr=[(t,j) for j,t in enumerate(ty) if t['basic']]
    shared=[p for t in tx for p in t['shared']]
    assert bool(arr)==(mode in ('normal','kill')), (i,mode,len(arr))
    if arr:
        expect=-1 if x['team']=='enemy' else 1
        assert all(p['dir']==expect and 28<=p["px"]<=47 for t,j in arr for p in t['basic'])
        assert all(any(h['before']>h['after'] and 0<=t['t']-h['t']<.22 for h in t['actorHits']) for t,j in arr)
        assert shared
        assert not any(t['shared'] for t in ty)
    if mode=='shield':assert all(h['before']==h['after'] for h in ty[-1]['actorHits'])
    if mode=='portal':assert ty[0]['portal']!=ty[-1]['portal'] and not ty[-1]['actorHits']
    if mode=='ability':assert ty[-1]['hits'] and all(not t['basic'] for t in ty)
    rows.append(dict(mode=mode,team=x['team'],width=x['width'],lane=x['lane'],ticks=len(tx),contact_ticks=len(arr),
        normal_damage=[h['before']-h['after'] for h in ty[-1]['actorHits']],special_damage=[h['before']-h['after'] for h in ty[-1]['hits']],
        original_shared_paints=len(shared),portal_start=ty[0]['portal'],portal_end=ty[-1]['portal']))
print(json.dumps({'paired_cases':len(rows),'paired_ticks':len(rows)*64,'corrupt_atlas_exact_ticks':len(c[0]['trace']),'entry_exact_ticks':len(e)*30,'entry':entry,'cases':rows},indent=2))
