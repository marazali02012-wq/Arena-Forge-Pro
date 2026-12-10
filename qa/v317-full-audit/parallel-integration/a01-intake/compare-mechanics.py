"""Check the visual worker's complete A01 trace pair without rerunning Chromium."""
from pathlib import Path
from itertools import product
import json,sys
S='d159429acc5be36a690835a61e3078fb202228d044fbcb36a0536284ba33daa8'
N='d14bde9285703c804d2bc13d0a172b98a91c107b157fafe464a28e0bcc26cee7'
p0,p1=map(Path,sys.argv[1:])
a,b=[json.loads(p.read_text()) for p in (p0,p1)]
assert (a['sha'],b['sha'])==(S,N)
scenes=('idle','walk','normal','hurt','special','grave')
expected={f'{w}-{t}-L{l}-{s}' for w,t,l,s in product((740,800),('ally','enemy'),range(3),scenes)}
m=[{r['key']:r for r in x['runs']} for x in (a,b)]
assert [len(x['runs']) for x in (a,b)]==[72]*2 and all(set(x)==expected for x in m)
k=('t','stones','alive','hp','xs','phase','jaw','captive','pulls','travel','targetDead','offset','attacks','portal','err')
out={s:{'cases':0,'ticks':0,'graves':0,'endHP':set(),'drawStatesCandidate':set(),'jawTicks':0} for s in scenes}
for name in sorted(expected):
 x,y=(z[name] for z in m)
 assert x['dims']==y['dims'] and y['dims'][4]=='2d'
 s=name.rsplit('-',1)[-1]; row=out[s];row['cases']+=1
 for p,q in zip(x['steps'],y['steps'],strict=True):
  assert all(p[f]==q[f] for f in k), (name,p['t'],[f for f in k if p[f]!=q[f]])
  assert not q['err']
  row['ticks']+=1
  row['jawTicks']+=bool(q['jaw'])
  row['drawStatesCandidate'].update((v['state'],v['nativeW']) for v in q['frames'])
 z=y['steps'][-1]; row['endHP'].add(tuple(z['hp']))
 row['graves']+=any(q['stones'] and not q['alive'] for q in y['steps'])
assert all(x['cases']==12 for x in out.values())
assert out['normal']['endHP']=={(3000,2948)}
assert out['hurt']['endHP']=={(2977,3000)}
assert out['special']['endHP']=={(150,124)} and out['special']['jawTicks']>0
assert out['grave']['graves']==12 and out['grave']['endHP']=={(0,3000)}
assert ('skill',960) in out['special']['drawStatesCandidate']
assert ('attack',960) in out['normal']['drawStatesCandidate'] and ('skill',960) not in out['normal']['drawStatesCandidate']
print(json.dumps({'stock':S,'candidate':N,'cases':72,'fields':k,'totalTicks':sum(x['ticks'] for x in out.values()),'scenes':out},default=lambda x:sorted(x),ensure_ascii=False,indent=2))
