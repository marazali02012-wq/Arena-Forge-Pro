from pathlib import Path
from PIL import Image,ImageChops
import json,hashlib
def read(f):
 q=json.loads(Path(f,'results.json').read_text())
 return q['results'] if isinstance(q,dict) else q
def equivalent(v,w):
 shifts=[]
 def compare(x,y,trail=()):
  if isinstance(x,dict) and isinstance(y,dict):
   assert set(x)==set(y),(trail,set(x),set(y))
   for k in x:
    if k=='fbx':continue
    compare(x[k],y[k],trail+(k,))
  elif isinstance(x,list) and isinstance(y,list):
   assert len(x)==len(y), (trail,len(x),len(y))
   for a,b in zip(x,y):compare(a,b,trail)
  elif x!=y:
   assert trail[-1] in ('y','ground') and any(k in trail for k in ('trail','vis','edge','visuals')) and isinstance(x,(int,float)) and isinstance(y,(int,float)),(trail,x,y)
   delta=round(y-x,4)
   assert abs(delta)<=2.01,(trail,x,y)
   shifts.append(delta)
 compare(v,w)
 return sorted(set(round(k,2) for k in shifts))
o={}
for kind,n in [('normal',11),('tunnel',16)]:
 a,b,c=[read(f'm07-{t}-{kind}') for t in ('before','after','corrupt')]
 assert len(a)==len(b)==n,(kind,len(a),len(b),n)
 assert len(c)==(1 if kind=='normal' else n)
 offsets=[equivalent(x,y) for x,y in zip(a,b)];fallback=[equivalent(x,y) for x,y in zip(a,c)]
 assert not any(t['fbx'] for x in c for t in x['trace'])
 result=[]
 for r in b:
  tr=r['trace']; p=[v for f in tr for v in f['fbx']]
  assert not any(s['errors'] for s in tr)
  if kind=='normal':
   h=tr[-1]['actorHits'];a0=r['mode']
   if a0=='normal':
    assert len(h)==2 and all(v['before']-v['after']==31 for v in h)
    for v in h:
     s=next(f for f in tr if abs(f['t']-v['t'])<.000001)
     assert [q[0] for q in s['fbx']]==[9]
   if a0 in ('tank','other'):assert not p
   if a0 in ('cancel','escape'):assert not any(q[0]>=30 for q in p)
   result.append(dict(team=r['team'],lane=r['lane'],case=a0,poses=len(p),steps=len(tr),damage=[v['before']-v['after'] for v in h]))
  else:
   h=tr[-1]['hits']; land=next(f for f in tr if f['hits']); hidden=[f for f in tr if f['buried']]
   assert len(h)==2 and all(v['before']-v['after']==30 for v in h)
   assert not land['buried'] and land['hittable'] and [q['k'] for q in land['fbx']]==[30]
   assert len(hidden)==16 and all(not t['hittable'] and not t['fbx'] and t['shieldProbe']['actual']==0 for t in hidden)
   ally='-ally-' in r['label'];trail=[q for f in hidden for q in f['trail']]
   assert len(trail)==(16 if ally else 0)
   assert not ally or (all(t['art']=='ridge' for t in trail) and len({t['frame'] for t in trail})==8)
   assert r['edge']['left'][0]['art']=='ridge' and r['edge']['fallback'][0]['art']=='legacy'
   assert r['edge']['realCancelled']=={'before':True,'poseAfter':False,'renders':0}
   assert not r['errors'] and any(e['lib']=='fx_302_earth' for e in land['events'])
   result.append(dict(case=r['label'],steps=len(tr),poses=len(p),buried=len(hidden),trail=len(trail),damage=[30,30]))
 o[kind]=dict(pairs=n,steps=sum(v['steps'] for v in result),cases=result,offsets=offsets,fallback_pairs=len(c),fallback_offsets=fallback)
t0,t1=[read(f'm07-strict-{v}') for v in ('before','after')]
assert len(t0)==len(t1)==16
o['strict_replay']=dict(pairs=16,y=[equivalent(x,y) for x,y in zip(t0,t1)])
a,b=[read(f'm07-entry-{v}') for v in ('before','after')]
assert len(a)==len(b)==6
o['entry']=dict(pairs=6,steps=sum(len(r['trace']) for r in a),y=[equivalent(x,y) for x,y in zip(a,b)])
shots=list(Path('m07-corrupt-normal').glob('ally-*.png'));eq=0
for f in shots:
 a,b=[Image.open(q).convert('RGB').crop((256,61,547,192)) for q in (Path('m07-before-normal',f.name),f)]
 eq+=not ImageChops.difference(a,b).getbbox()
o['normal']['fallback_capture']=dict(frames=len(shots),pixel_equal=eq)
o['sha256']={n:hashlib.sha256(Path(n).read_bytes()).hexdigest() for n in ['m06-fbx.html','m07-fbx.html','m07-onizleme.mp4']}
Path(__file__).with_name('verified.json').write_text(json.dumps(o,indent=2)+'\n')
print({k:{q:o[k][q] for q in ['pairs','steps','fallback_pairs','offsets']} for k in ['normal','tunnel']})
print(o['entry'],o['normal']['fallback_capture'])
