import sys,json,math
from pathlib import Path
o,n=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
fast='--mechanics-only' in sys.argv
assert len(o)==len(n)>0
def core(z):return {k:v for k,v in z.items() if k not in ('poses','draws','fk')}
count=0
for a,b in zip(o,n):
 tag=b['label'];w,l,team,k=tag.split('-');assert a['label']==tag and a['init']==b['init'] and len(a['trace'])==len(b['trace']),tag
 tr=b['trace'];t=tr[-1];past=[]
 for j,(x,y) in enumerate(zip(a['trace'],tr)):
  assert core(x)==core(y),(tag,j,[l for l in core(x) if core(x)[l]!=core(y)[l]])
  for uid,pos,lane,start in y['draws']:
   assert uid==5 and lane==int(l) and any(h[0]==uid and (h[3]<h[2] or h[5]<h[4]) and h[6]==start for h in y['hits']),(tag,j,y['draws'])
   assert 0<=y['t']-start<.31,(tag,j,start,y['t'])
   past.append(uid)
 count+=len(tr)
 hits=[(h[0],h[2]-h[3],h[4]-h[5],h[6]) for h in t['hits']]
 if k in ('full','lite'):
  assert [(v[0],v[1]) for v in hits]==[(6,23),(5,15)],(tag,hits)
  assert .099<=hits[1][3]-hits[0][3]<=.141
  assert len({f[0] for z in tr for f in z['fx'] if f[1]=='scout_arrow'})==1
  if not fast:
   assert past and (k!='full' or sum(z['fk'] is not None for z in tr)>18),(tag,past)
 if k in ('lost','outside','behind'):
  assert len(hits)==1 and hits[0][0]==6 and not past,(tag,hits,past)
 if k=='immune2':
  assert len(hits)==1 or (hits[1][1]==0 and hits[1][2]==0),(tag,hits)
  assert not past,(tag,past)
 if k=='sourceDead':
  assert [(v[0],v[1]) for v in hits]==[(6,23),(5,15)],(tag,hits)
  if not fast:assert past,(tag,past)
 if k=='shield2':
  assert len(hits)==2 and hits[1][1]==0 and hits[1][2]>0,(tag,hits)
  if not fast: assert past,(tag,past)
 if k in ('normal','absent','death','stun'):
  assert not hits and not past,(tag,hits,past)
 print(tag,hits,'contact_frames',len(past))
print(len(n),'paired cases;',count,'identical ticks')
