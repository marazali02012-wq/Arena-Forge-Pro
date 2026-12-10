from pathlib import Path
import json,sys
p=[json.loads((Path(d)/'trace.json').read_text()) for d in sys.argv[1:]]
assert len(p)==2 and set(p[0]['rows'])==set(p[1]['rows']) and len(p[0]['rows'])==8
assert [v['sha'] for v in p]==['585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777','4aa8b6ac3a7fc67abe2a4563d8caf665578af673a0cdc2238dcada683deab70a']
def mech(row):
 return {k:row[k] for k in ('ts','order','paths','combat','gameRng','portal')}|{k:{n:row[k][n] for n in ('hp','x','hit','dir','phase','team','vis')} for k in ('a','b')}
cases={}
for k,x in p[0]['rows'].items():
 y=p[1]['rows'][k]
 assert len(x)==len(y)==85 and all(mech(a)==mech(b) for a,b in zip(x,y)),k
 i=min(range(len(x)),key=lambda i:abs(x[i]['a']['x']-x[i]['b']['x']))
 r=x[i]
 cases[k]={'nearestStep':i,'nearestWorldX':abs(r['a']['x']-r['b']['x']),'order':r['order'],'paths':r['paths'],'giant_vis':r['a']['vis'],'minion_vis':r['b']['vis'],'hp':[r['a']['hp'],r['b']['hp']],'portal':r['portal']}
print(json.dumps({'sha':[v['sha'] for v in p],'equalRows':8*85,'cases':cases},ensure_ascii=False,indent=2))
