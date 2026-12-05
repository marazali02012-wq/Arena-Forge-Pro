from pathlib import Path
import json,hashlib
from PIL import Image,ImageChops
def read(d):
 x=json.loads(Path(d,'results.json').read_text())
 return x.get('results') if isinstance(x,dict) else x
def strip(r):
 return {**r,'trace':[{k:v for k,v in f.items() if k not in ('pose','ramStock','canvasSHA')} for f in r['trace']]}
def check_fallback(kind):
 a=f'm04-before-{kind}'; b=f'm04-corrupt-{kind}'; x,y=read(a)[0],read(b)[0]
 assert not any(s['pose'] for s in y['trace'])
 frames=list(Path(b).glob('ally-*.png'))
 assert len(frames)>=27,(kind,len(frames))
 if kind=='special':
  a,b=[read(f'm04-stock-{k}')[0] for k in ('before','corrupt')]
  assert strip(a)==strip(b) and not any(r['pose'] for r in b['trace'])
  assert sum(len(t['flight']) for t in a['trace'])==13
  q,r=[read(f'm04-canvas-{k}')[0] for k in ('before','corrupt')]
  for m,n in zip(q['trace'],r['trace']):
   assert {k:v for k,v in m.items() if k not in ('canvasSHA','flight')}=={k:v for k,v in n.items() if k not in ('canvasSHA','flight')}
   assert len(m['flight'])==len(n['flight'])
   for x1,y1 in zip(m['flight'],n['flight']):
    assert x1[:1]+x1[2:]==y1[:1]+y1[2:] and abs(x1[1]-y1[1])<=3
  return dict(steps=len(a['trace']),landing_draw_exact=13,current_pose_draws=0,screen_not_exact='different viewport alignment in capture runs; separate same-layout replay used for exact VFX coordinates')
 assert strip(x)==strip(y)
 for f in frames:
  p=Image.open(f).convert('RGB');q=Image.open(Path(a,f.name)).convert('RGB')
  assert ImageChops.difference(p,q).getbbox() is None,(kind,f.name)
 return dict(steps=len(x['trace']),pixel_equal=len(frames))
o={}
for kind,count in [('normal',11),('special',8)]:
 a,b,c=(read(f'm04-{d}-{kind}') for d in ['before','after','verified'])
 assert len(a)==len(b)==len(c)==count
 assert [strip(x) for x in a]==[strip(y) for y in b]==[strip(z) for z in c]
 cases=[]
 for r in c:
  tr=r['trace']; assert all(x['errors']==0 for x in tr)
  pose=[k for f in tr for k in f['pose']]
  assert all(int(k[0])==k[0] and 0<=k[0]<48 and k[3] in (-1,1) for k in pose)
  last=tr[-1]; hits=last.get('hits') or last.get('actorHits') or []
  if kind=='normal':
   if r['mode']=='normal':
    assert [h['before']-h['after'] for h in hits]==[50,33]
    stamps=[h['t'] for h in hits]
    for t in stamps:
     draw=next(q for q in tr if abs(q['t']-t)<.000001)
     assert [cell[0] for cell in draw['pose']]==[9], (r['team'],r['lane'],draw['pose'])
   if r['mode'] in ['other','tank']:assert not pose
  else:
   if r['mode']=='normal':
    assert len(hits)==4 and [h['before']-h['after'] for h in hits]==[34]*4
    f=next(q for q in tr if abs(q['t']-hits[0]['t'])<.000001)
    assert [cell[0] for cell in f['pose']]==[42] and f['flight'],(r['team'],r['lane'],f['pose'],f['flight'])
   if r['mode']=='cancel':assert not hits and not any(x[0]>=30 for x in pose)
   if r['mode']=='other':assert not pose
  cases.append(dict(team=r['team'],lane=r['lane'],mode=r['mode'],steps=len(tr),source_cells=len(pose),
    damage=[h['before']-h['after'] for h in hits],phase_cells=sorted({int(x[0]) for x in pose}),
    old_vfx_draws=sum(len(x.get('basic',[]))+len(x.get('flight',[])) for x in tr)))
 o[kind]=dict(pairs=count,steps=sum(v['steps'] for v in cases),checks=cases,fallback=check_fallback(kind))
e,f=[read(f'm04-entry-{k}') for k in ('before','after')]
assert e==f and len(e)==6
o['entry_grave']=dict(pairs=len(e),steps=sum(len(v['trace']) for v in e))
o['sha256']={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ['m03-fbx-v2.html','m04-candidate.html','m04-fbx-onizleme.mp4']}
Path(__file__).with_name('verified.json').write_text(json.dumps(o,indent=2)+'\n')
print(json.dumps({k:[o[k]['pairs'],o[k]['steps'],o[k]['fallback']] for k in ['normal','special']}))
