from pathlib import Path
import json,hashlib
A=Path('m01-before-v2');B=Path('m01-after')
def read(path):return json.loads(path.read_text())
def compare(a,b):
 dy=set()
 def walk(x,y,t=()):
  if isinstance(x,dict):
   assert set(x)==set(y),(t,set(x)^set(y))
   for k in x:
    if k not in ['label','labels','overlap']:walk(x[k],y[k],t+(k,))
  elif isinstance(x,list):
   assert len(x)==len(y),(t,len(x),len(y))
   for i,(v,w) in enumerate(zip(x,y)):walk(v,w,t+(i,))
  elif x!=y:
   assert t[-1] in ('y','b','top') and {'vis','paint','mesh','numbers'}.intersection(t) and isinstance(x,(float,int)) and isinstance(y,(float,int)),(t,x,y)
   delta=round(y-x,4)
   assert abs(delta)<=3.6,(t,delta)
   dy.add(delta)
 walk(a,b);return sorted(dy)
out={}
for part in ['main','negative','repeat']:
 if part=='main':
  a,b=[read(Path(p,'results.json'))[v] for p,v in [(A,'base'),(B,'candidate')]]
 else:a,b=[read(Path(p,f'{v}-{part}.json')) for p,v in [(A,'base'),(B,'candidate')]]
 assert len(a)==len(b)=={'main':8,'negative':3,'repeat':2}[part]
 out[part]=[]
 for x,y in zip(a,b):
  deltas=compare(x,y)
  if part=='repeat':
   out[part].append({'check':len(out[part]),'y_delta':deltas});continue
  xx=x['trace'];yy=y['trace']
  overlaps=[sum(1 for z in w if z['overlap']) for w in (xx,yy)]
  n=[sum(1 for z in w if z['labels']) for w in (xx,yy)]
  assert overlaps[1]==0 and n[1]==n[0],(y.get('label',y.get('mode')),overlaps,n)
  out[part].append({'label':y.get('label',y.get('mode')),'frames':len(yy),'overlaps':overlaps,'counts_visible':n,'y_delta':deltas})
assert sum(x['overlaps'][0] for x in out['main'])>0
out['sha256']={f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in ['before.html','m01-fix.html','m01-damage-caption.mp4']}
Path(__file__).with_name('verified.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
