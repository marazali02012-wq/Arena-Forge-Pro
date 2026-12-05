import json,math,hashlib,subprocess
from pathlib import Path
def read(d,f='results.json'):return json.loads(Path(d,f).read_text())
out={}
for mode,left,right in [('cold','gait-current','gait-cold-candidate'),('warm','gait-warm-before','gait-warm-after')]:
 a,b=[read(x) for x in (left,right)];assert len(a)==len(b)==12
 data=[]
 for x,y in zip(a,b):
  assert x.keys()==y.keys() and x['init']==y['init']
  before=x['trace'];after=y['trace']; assert len(before)==len(after)==135,(mode,x['card'])
  delta=[]
  for i,(t,u) in enumerate(zip(before,after)):
   columns=['actor','targets','hits','t','phase','event','ward','errors','renderedX','laneX','renderY','groundY']
   assert all(t[v]==u[v] for v in columns) and not t['errors'],(mode,x['card'],i)
   assert t['draw']['hits']==u['draw']['hits']
   dz=max([abs(t['soil'][j][0]-u['soil'][j][0]) for j in (0,1)]) if t['soil'] and u['soil'] else 0
   if x['card']=='af37_agir_zirhli':assert dz==0
   if dz>.01:delta.append(i)
  if x['card']=='af37_kilicli_asker' and mode=='cold':
   edges=[abs(before[i]['soil'][0][0]-before[0]['soil'][0][0]) for i in range(1,5)]
   fixed=[abs(after[i]['soil'][0][0]-after[0]['soil'][0][0]) for i in range(1,5)]
   assert max(fixed)<.01 and max(edges)>7,(x['team'],x['lane'],edges,fixed)
   assert delta and min(delta)==1 and max(delta)<10
   data.append({'team':x['team'],'lane':x['lane'],'unchanged_after_tick':max(delta)+1,'pinned_old_delta_css':max(edges),'pinned_new_delta_css':max(fixed)})
 out[mode]={'fixtures':12,'rows':1620,'m01_cold_plant':data}
# Separate normal/special FBX regression on the actual two-card squad.
for part in ['results.json','candidate-negative.json','candidate-repeat.json']:
 a,b=[read(x,part) for x in ['m01-after','m01-gait-regression']]
 if isinstance(a,dict):a=a['candidate'];b=b['candidate']
 assert len(a)==len(b)
 for x,y in zip(a,b):
  if part=='candidate-repeat.json':
   assert x==y;continue
  assert len(x['trace'])==len(y['trace'])
  # The gait deliberately moves only the grounded foot close to spawn. Strike state/HP/real event logs are invariant.
  for z,w in zip(x['trace'],y['trace']):
   for k in ['t','hp','targetX','positions','hits','events','phases','overlap','goldStrokes','errors','paint','mesh']:
    if k in z:assert z[k]==w[k],(part,x.get('label',x.get('mode')),k,z[k],w[k])
 out['m01_fbx_regression_'+part]={'cases':len(b),'steps':sum(len(x.get('trace',[])) for x in b)}
out['sha']={f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in ['m01-fix.html','m01-gait.html','m01-first-step.mp4']}
Path(__file__).with_name('verified.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
