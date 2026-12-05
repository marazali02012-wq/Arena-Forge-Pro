from pathlib import Path
import hashlib,json
from PIL import Image,ImageChops
def read(folder):
 d=json.loads(Path(folder,'results.json').read_text())
 return d['results'] if isinstance(d,dict) else d
def without(r,k='pose'):
 return {**r,'trace':[{a:b for a,b in q.items() if a!=k} for q in r['trace']]}
def pose_cells(q):return [p[0] for p in q['pose']]
o={}
for typ,count in [('normal',9),('special',9)]:
 a,b,c=[read(f'm05-{f}-{typ}') for f in ('before','v2','corrupt')]
 assert len(a)==len(b)==count
 drift=[]
 for x,y in zip(a,b):
  v,w=without(x),without(y)
  if v==w:continue
  assert typ=='special'
  for t,u in zip(v['trace'],w['trace']):
   for k in ['flight','wind']:
    q,z=t.pop(k),u.pop(k)
    assert len(q)==len(z)
    for m,n in zip(q,z):
     assert m[:1]+m[2:]==n[:1]+n[2:]
     drift.append(round(n[1]-m[1],6))
  assert v==w
 assert not drift or (len(set(drift))==1 and abs(drift[0])<=3)

 assert len(c)==1
 assert without(a[0])==without(c[0]),(typ,'fallback trace')
 assert not any(k['pose'] for k in c[0]['trace'])
 shots=list(Path(f'm05-corrupt-{typ}').glob('ally-*.png'));eq=0
 for f in shots:
  x,y=[Image.open(p).convert('RGB') for p in [Path(f'm05-before-{typ}',f.name),f]]
  eq+=not ImageChops.difference(x.crop((247,62,545,185)),y.crop((247,62,545,185))).getbbox()
 assert eq==len(shots) and eq>=26
 cases=[]
 for x in b:
  t=x['trace'];cells=[z for f in t for z in pose_cells(f)]
  assert all(int(c)==c and 0<=c<48 for c in cells)
  h=t[-1].get('actorHits',t[-1].get('hits',[]))
  dmg=[v['before']-v['after'] for v in h]
  if x['mode']=='normal':
   if typ=='normal':
    assert dmg==[19]*4
    for v in h:assert pose_cells(next(f for f in t if abs(f['t']-v['t'])<.000001))==[9]
   else:
    assert dmg==[18,11]
    impact=next(f for f in t if abs(f['t']-h[0]['t'])<.000001)
    assert pose_cells(impact)==[40] and impact['wind'] and impact['flight']
    pos=impact['actor'][1];dest=impact['targets'][0][1]
    assert (pos>dest) if x['team']=='ally' else (pos<dest)
    assert all(0<=q[5]<=11 for y in t for q in y['flight'])
  if typ=='special' and x['mode'] in ('escape','cancel'):
   assert not h and not any(p>=40 for p in cells)
  if x['mode'] in ('other','tank'):assert not cells
  cases.append(dict(side=x['team'],lane=x['lane'],mode=x['mode'],steps=len(t),pose_draws=len(cells),damage=dmg,
                    first=isinstance(x['init'],dict) and x['init']['actor']['x'] or (x['init'][0][1] if not isinstance(x['init'],dict) else None),
                    last=t[-1]['actor'].get('x') if isinstance(t[-1]['actor'],dict) else t[-1]['actor'][1]))
 o[typ]=dict(pairs=count,steps=sum(x['steps'] for x in cases),fallback_steps=len(c[0]['trace']),fallback_pixel_equal=eq,fallback_capture_count=len(shots),uniform_viewport_y_shift=drift[0] if drift else 0,cases=cases)
u,v=[read('m05-clean-'+d) for d in ('before','v2')]
assert [without(x) for x in u]==[without(x) for x in v] and len(u)==2
assert all(len(x['trace'][-1]['actorHits'])==4 for x in v)
o['clean_preview']=dict(pairs=2,steps=128)
e,f=[read(f'm05-entry2-{d}') for d in ['before','after']]
assert len(e)==len(f)==6
entry_shifts=[]
for a,b in zip(e,f):
 dy={}
 for m,n in zip(a['trace'],b['trace']):
  u,v=m.pop('visuals'),n.pop('visuals')
  assert len(u)==len(v)
  for x,y in zip(u,v):
   assert {k:z for k,z in x.items() if k!='y'}=={k:z for k,z in y.items() if k!='y'}
   dy.setdefault(x['key'],set()).add(round(y['y']-x['y'],6))
 assert all(len(h)==1 and abs(next(iter(h)))<=3 for h in dy.values()),dy
 assert a==b
 entry_shifts.append({k:next(iter(h)) for k,h in dy.items()})
o['entry_grave']=dict(pairs=len(e),steps=sum(len(x['trace']) for x in e),uniform_y_shift=entry_shifts)
o['sha256']={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ['m04-fbx.html','m05-v1.html','m05-v2.html','m05-onizleme.mp4']}
Path(__file__).with_name('verified.json').write_text(json.dumps(o,indent=2)+'\n')
print({k:{x:v[x] for x in ['pairs','steps','fallback_steps','fallback_pixel_equal','fallback_capture_count']} for k,v in o.items() if k in ['normal','special']})
