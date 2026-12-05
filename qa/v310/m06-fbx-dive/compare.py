from pathlib import Path
from PIL import Image,ImageChops
import hashlib,json
def rows(n):
 q=json.loads(Path(n,'results.json').read_text())
 return q['results'] if isinstance(q,dict) else q
def stripped(r,keys=('pose','fbPose')):
 return {**r,'trace':[{k:v for k,v in p.items() if k not in keys} for p in r['trace']]}
o={}
for kind,n in [('normal',11),('dive',8)]:
 if kind=='normal':
  a,b=[rows(f'm06-{v}-normal') for v in ['before','after']]
 else:a,b=[rows(f'm06-fast-{v}') for v in ['before','after']]
 c=rows(f'm06-corrupt-{kind}')
 assert len(a)==len(b)==n,(kind,len(a),len(b),n)
 assert len(c)==(1 if kind=='normal' else n)
 out=[];drift=[]
 def equivalent(x,y):
  p,q=stripped(x),stripped(y)
  if p==q:return
  assert kind=='dive'
  deviations=set()
  for t,u in zip(p['trace'],q['trace']):
   for k in ['vis','label','atlasFrames']:
    m,n=t.pop(k),u.pop(k)
    vv=list(zip(m,n)) if isinstance(m,list) and isinstance(n,list) else [(m,n)]
    if isinstance(m,list):assert len(m)==len(n)
    for j,z in vv:
     if j==z:continue
     assert isinstance(j,dict) and isinstance(z,dict)
     yKeys={'y','ownerY','ground'}
     assert {i:v for i,v in j.items() if i not in yKeys}=={i:v for i,v in z.items() if i not in yKeys}
     deviations.update(round(z[a]-j[a],5) for a in yKeys if a in j and a in z)
  assert p==q and all(abs(x)<=2.01 for x in deviations),deviations
  drift.append(sorted(deviations))
 for x,y in zip(a,b):equivalent(x,y)
 for x,y in zip(a,c):equivalent(x,y)
 for r in c:assert not any(f.get('fbPose',f.get('pose',[])) for f in r['trace'])
 for r in b:
  tr=r['trace']; pose=[p for s in tr for p in s.get('fbPose',s.get('pose',[]))]
  assert all(not x['errors'] for x in tr)
  if kind=='normal':
   m=r['mode'];h=tr[-1]['actorHits']
   if m=='normal':
    assert len(h)==3 and all(p['before']-p['after']==24 for p in h)
    for v in h:
     s=next(x for x in tr if abs(x['t']-v['t'])<.000001)
     assert [f[0] for f in s['pose']]==[9]
   if m in ('other','tank'):assert not pose
   if m in ('escape','cancel'):
    assert not any(p[0]>=41 for p in pose)
   out.append(dict(mode=m,team=r['team'],lane=r['lane'],poses=len(pose),steps=len(tr),damage=[v['before']-v['after'] for v in h]))
  else:
   air=[s for s in tr if s['air']]
   h=tr[-1]['hits']; event=next(f for f in tr if f['hits'])
   assert len(air)==15 and all(not s['hittable'] and s['airProbe']['actual']==0 for s in air)
   assert len(h)==1 and h[0]['before']-h[0]['after']==28
   assert [x['cell'] for x in event['fbPose']]==[41] and event['hittable']
   hidden='enemy' in r['label']
   assert all(bool(f['fbPose'])!=hidden for f in air)
   assert len({j['frame'] for f in tr for j in f['atlasFrames']})==12
   out.append(dict(label=r['label'],steps=len(tr),air=len(air),pose_draws=len(pose),air_poses=sum(len(f['fbPose']) for f in air),damage=28))
 o[kind]=dict(pairs=n,steps=sum(a['steps'] for a in out),fallback_pairs=len(c),traces=out,viewport_uniform_y=drift)
a,b=[rows(f'm06-entry-{d}2') for d in ('before','after')]
assert a==b and len(a)==6
o['entry_grave']=dict(pairs=6,steps=sum(len(x['trace']) for x in a))
frames=list(Path('m06-corrupt-normal').glob('ally-*.png'))
for f in frames:
 a,b=[Image.open(q).convert('RGB').crop((253,56,553,190)) for q in (Path('m06-before-normal',f.name),f)]
 assert ImageChops.difference(a,b).getbbox() is None
assert len(frames)==26
o['normal']['fallback_pixel_equal']=len(frames)
o['sha256']={s:hashlib.sha256(Path(s).read_bytes()).hexdigest() for s in ('m05-fbx.html','m06-fbx.html','m06-onizleme.mp4')}
Path(__file__).with_name('verified.json').write_text(json.dumps(o,indent=2)+'\n')
print({k:[o[k][q] for q in ['pairs','steps','fallback_pairs','viewport_uniform_y']] for k in ['normal','dive']})
