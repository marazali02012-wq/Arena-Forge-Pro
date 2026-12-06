import sys,json,math
from pathlib import Path
o,n=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]];fast='--mechanics-only' in sys.argv
assert len(o)==len(n)>0
def core(z):return {k:v for k,v in z.items() if k not in ('poses','draws','fk')}
count=0
for a,b in zip(o,n):
 tag=b['label'];k=tag.split('-')[-1];assert a['label']==tag and a['init']==b['init'] and len(a['trace'])==len(b['trace']),tag
 tr=b['trace'];t=tr[-1];draw=set()
 for j,(x,y) in enumerate(zip(a['trace'],tr)):
  assert core(x)==core(y),(tag,j,[v for v in core(x) if core(x)[v]!=core(y)[v]])
  for typ,i,v,at in y['draws']:
   draw.add((typ,i))
   if typ=='flight':
    assert at>= (.12 if i else 0) and any(f[1]==(0 if i else 2) and f[3]==v for f in y['fx']),(tag,j,typ,i,v)
   else:
    assert any(h[0]==v and h[6]==at and (h[2]>h[3] or h[4]>h[5]) for h in y['hits']),(tag,j,typ,i,v)
 count+=len(tr)
 hits=[(h[0],h[2]-h[3],h[4]-h[5],h[6]) for h in t['hits']]
 if k in ('full','lite','single','sourceDead'):
  end=6 if k=='single' else 2
  assert [(v[0],v[1]) for v in hits]==[(6,16),(end,13)],(tag,hits)
  assert .119<=hits[1][3]-hits[0][3]<=.161
  f={v[0]:v for z in tr for v in z['fx']};assert len(f)==2
  if not fast:
   assert draw=={('flight',0),('flight',1),('hit',0),('hit',1)},(tag,draw)
   if k in ('full','single'):assert sum(z['fk'] is not None for z in tr)>18,(tag,draw)
 if k in ('lost','singleLost','otherLane'):
  assert len(hits)==1 and hits[0][0]==6 and ('hit',1) not in draw,(tag,hits,draw)
 if k=='lateImmune':
  assert len(hits)==1 or (hits[1][1]==0 and hits[1][2]==0),(tag,hits)
  assert ('hit',1) not in draw,(tag,draw)
 if k=='lateWard':
  assert len(hits)==2 and hits[1][1]==0 and hits[1][2]>0,(tag,hits)
  if not fast:assert ('hit',1) in draw,(tag,draw)
 if k in ('normal','absent','death','stun'):
  assert not hits and ('hit',0) not in draw and ('hit',1) not in draw,(tag,hits,draw)
 if k=='lite':assert not any(z['fk'] for z in tr)
 print(tag,hits,'draws',sorted(draw))
print(len(n),'paired cases;',count,'identical ticks')
