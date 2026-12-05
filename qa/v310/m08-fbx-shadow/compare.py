from pathlib import Path
import hashlib,json,sys
from PIL import Image,ImageChops
def read(f): return json.loads(Path(f,'results.json').read_text())
def equivalent(a,b,mode='active'):
 shifts=set()
 def walk(x,y,t=()):
  if isinstance(x,dict):
   assert set(x)==set(y),(t,set(x),set(y))
   for k in x: walk(x[k],y[k],t+(k,))
  elif isinstance(x,list):
   if t[-1:] in [('paints',),('visuals',)]: x=[i for i in x if i.get('type',i.get('key'))!='fbx'];y=[i for i in y if i.get('type',i.get('key'))!='fbx']
   assert len(x)==len(y),(t,len(x),len(y))
   for n,(v,w) in enumerate(zip(x,y)):walk(v,w,t+(n,))
  elif x!=y:
   assert t[-1:] in [('y',)] and {'vis','paints','visuals'}.intersection(t) and x is not None and y is not None,(t,x,y)
   delta=round(y-x,4);assert abs(delta)<=2.01,(t,delta)
   shifts.add(delta)
 walk(a,b);return sorted(shifts)
def alt(r):return [int(p['a'][0]//128+8*(p['a'][1]//128)) for p in r['paints'] if p['type']=='fbx']
a,b,c=[read(f) for f in ('qa-before','qa-after-v4','qa-broken')];entries=[read('entry-'+v) for v in ('before','after')]
assert len(a)==len(b)==17 and len(c)==1 and all(len(q)==6 for q in entries)
stats=[]
for x,y in zip(a,b):
 t=y['trace'];h=t[-1]['hits'];n=t[-1]['normal'];mode=y['mode']; shifts=equivalent(x,y)
 assert all(s['vis'] for s in t)
 if mode in ('other','empty'):assert not any(alt(r) for r in t)
 if mode in ('basic','kill','shield'):
  assert any(alt(r) for r in t)
  for hit in n:
   hitrow=next(r for r in t if r['t']==hit['t'])
   assert alt(hitrow)==[8],(y['label'],hit,alt(hitrow))
  if mode=='basic':
   dmg=[r['before']-r['after'] for r in n];assert dmg==[38,26,26],(y['label'],dmg)
 if mode in ('soft','hard'):
  assert len(h)==1 and h[0]['before']-h[0]['after']==(39 if mode=='soft' else 31)
  hit=next(r for r in t if r['t']==h[0]['t']);assert alt(hit)==[31],(y['label'],hit,alt(hit))
  assert any(alt(r) and 20<=alt(r)[0]<=30 for r in t if r['t']<hit['t'])
  assert any(p['type']=='cut3d' for r in t for p in r['paints']) and any(p['type']=='shadow-X' for r in t for p in r['paints'])
 if mode=='cancel':
  assert any(alt(r) for r in t)
  assert not any(k>=31 for r in t for k in alt(r)) and not h
 stats.append(dict(label=y['label'],steps=len(t),foe_hp=[r['before']-r['after'] for r in n+h],cells=sorted({k for r in t for k in alt(r)}),fx=sorted({p['type'] for r in t for p in r['paints'] if p['type']!='fbx'}),delta_y=shifts))
fallback=equivalent(a[0],c[0]);assert not any(alt(r) for r in c[0]['trace'])
eq=0
for k in range(50):
 p='motion/basic/ally/'+f'{k:04}.png'
 x,y=[Image.open(Path(f,p)).convert('RGB').crop((397,128,719,291)) for f in ('qa-before','qa-broken')]
 eq+=not bool(ImageChops.difference(x,y).getbbox())
ent=[]
for x,y in zip(*entries):
 offsets=equivalent(x,y)
 t=y['trace'];special=[r for r in t if any(p['key']=='fbx' for p in r['visuals'])]
 assert all(not r['hidden'] for r in special),(y['team'],y['kind'])
 if y['kind']=='ambush':assert special
 else:assert not special
 ent.append(dict(team=y['team'],kind=y['kind'],fbx_draw_ticks=len(special),hidden_ticks=sum(s['hidden'] for s in t),steps=len(t),delta_y=offsets))
o={'paired':stats,'entry':ent,'corrupt':{'steps':len(c[0]['trace']),'combat_crop_pixels_equal_frames':eq,'delta_y':fallback},'sha256':{f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in ['before.html','after-v4.html','m08-onizleme.mp4']}}
Path(__file__).with_name('verified.json').write_text(json.dumps(o,indent=2)+'\n')
print([(v['label'],v['foe_hp'],v['cells'],v['delta_y']) for v in stats]);print(ent,o['corrupt'])
