from pathlib import Path
import json,sys
a,b=map(Path,sys.argv[1:3]);res=[]
for qa in ('normal','low'):
 before=json.loads((a/qa/'matrix.json').read_text());after=json.loads((b/qa/'matrix.json').read_text())
 assert len(before)==len(after)==18
 for x,y in zip(before,after):
  assert x['pre']['atlas']==0 and y['pre']['atlas']==480
  del x['pre']['atlas'];del y['pre']['atlas']
  assert {k:v for k,v in x.items() if k!='trace'}=={k:v for k,v in y.items() if k!='trace'}
  bx=x['trace'];by=y['trace'];assert len(bx)==len(by)==115
  for p,q in zip(bx,by):
   keys={'orange','green','atlas','loc'}
   assert {k:v for k,v in p.items() if k not in keys}=={k:v for k,v in q.items() if k not in keys},(qa,x['mode'],p,q)
  res.append(dict(quality=qa,team=x['team'],lane=x['lane'],width=x['width'],mode=x['mode'],frames=len(bx),
   burn_old=sum(p['orange'] for p in bx),burn_new=sum(p['atlas'] for p in by),poison_old=sum(p['green'] for p in bx),
   poison_new=sum(p['green'] for p in by),m46_faces=sum(p['m46'] for p in by),end_hp=by[-1]['t'][4],
   healing=next((p['heal'] for p in by if p['heal']),None)))
out={'pairs':len(res),'steps':sum(v['frames'] for v in res),'unchanged':['HP','status accumulation and timing','source expiry','heal/cleanse','position','portal HP','M46 dedicated poison draw','JavaScript errors'],'cases':res}
Path(sys.argv[3]).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(out['pairs'],out['steps'])
