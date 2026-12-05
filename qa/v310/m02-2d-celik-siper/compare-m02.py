import json,sys,hashlib
from pathlib import Path
def load(p):return json.loads(Path(p).read_text())
b=load('m2-base/results.json');c=load('m2-candidate-v2/results.json');assert len(b)==len(c)==8
summary=[]
for a,x in zip(b,c):
 assert a['label']==x['label'] and a['init']==x['init'] and a['errors']==x['errors']==[]
 old,new=a['trace'],x['trace'];assert len(old)==len(new)
 for v,w in zip(old,new):
  assert {k:z for k,z in v.items() if k not in ['pivot','blade','tipReach']}=={k:z for k,z in w.items() if k not in ['pivot','blade','tipReach']}
 assert all(y['pivot'] is None for y in old)
 piv=[y['pivot'] for y in new if y['pivot'] is not None]
 blade=[y['blade'] for y in new if y['blade'] is not None]
 assert all(y['tipReach'] is not None and y['tipReach']<1.12 for y in new if y['pivot'] is not None)
 assert len(piv)>=20 and min(piv)<.78 and min(blade)<-95 and max(blade)>25
 hit=next(y for y in new if y['event'] and len(y['hits'])==3)
 summary.append({'case':x['label'],'ticks':len(new),'attack_events':hit['hits'],'ward_seconds':round(hit['ward']-hit['event']['t'],5),'actor_reduction':hit['actor']['dr'],'ally_reduction':hit['ally']['dr'],'pose_frames':len(piv),'maximum_tip_reach_ratio':max(y['tipReach'] for y in new if y['pivot'] is not None),'minimum_width':min(piv),'blade_angle_span':[min(blade),max(blade)]})
out={'base_sha256':hashlib.sha256(Path('candidate-v2.html').read_bytes()).hexdigest(),'candidate_sha256':hashlib.sha256(Path('candidate-m02-v2.html').read_bytes()).hexdigest(),'cases':summary}
p=Path('m2-repeat-final/cooldown.json')
if p.exists():out['repeat']=load(p)
d=Path('m02-result.json'); d.write_text(json.dumps(out,indent=2)+'\n'); print('M02 mechanism parity and visual pose gates PASS')
