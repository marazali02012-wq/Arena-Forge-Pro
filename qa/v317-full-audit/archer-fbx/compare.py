from pathlib import Path
import math,json,sys
before,after=(json.loads(Path(p).read_text()) for p in sys.argv[1:])
assert len(before['cases'])==len(after['cases'])==2
result=[]
for old,new in zip(before['cases'],after['cases']):
 assert (old['width'],old['team'])==(new['width'],new['team'])
 a,b=old['frames'],new['frames']
 assert len(a)==len(b)==110
 assert all(not r['grip'] for r in a)
 for i,(x,y) in enumerate(zip(a,b)):
  for key in ['t','phase','hp','enemyHp','x','enemyX','hits','facing','resolved','feet']:
   assert x[key]==y[key],(new['width'],i,key,x[key],y[key])
  trim=lambda l:[{k:v for k,v in p.items() if k not in ('x0','y0')} for p in l]
  assert trim(x['flights'])==trim(y['flights'])
 launches=[]; seen=set()
 for r in b:
  for p in r['flights']:
   if p['t0'] in seen:continue
   seen.add(p['t0'])
   assert r['draw'] and r['grip'] and abs(r['grip'][0])<1e-7 and r['t']==p['t0'],(r,p)
   delta=math.hypot(p['x0']-r['muzzle']['x']-p['off'][0],p['y0']-r['muzzle']['y']-p['off'][1])
   assert delta<.05,delta
   launches.append(delta)
 result.append(dict(width=new['width'],team=new['team'],real_releases=len(launches),max_origin_error_css_px=max(launches),fbx_painted=sum(r['draw'] for r in b),hits=b[-1]['hits'],enemy_hp=b[-1]['enemyHp'],steps=len(b)))
print(json.dumps({'base':before['sha256'],'candidate':after['sha256'],'cases':result},indent=2))
