import sys,json,math,collections
from pathlib import Path
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
quick='--mechanics-only' in sys.argv
assert A and len(A)==len(B)
C=collections.Counter()
for a,b in zip(A,B):
 label=a['label'];kind=label.rsplit('-',1)[1];assert label==b['label'] and a['init']==b['init']
 aa,bb=a['trace'],b['trace'];assert len(aa)==len(bb) and len(aa) in (54,78)
 for i,(x,y) in enumerate(zip(aa,bb)):
  K=('fk','poses','draws');assert {k:v for k,v in x.items() if k not in K}=={k:v for k,v in y.items() if k not in K},(label,i)
  assert not x['draws'] and not y['errors']
  C['steps']+=1
  for tag,*v in set(map(tuple,y['draws'])):
   if tag=='wind':
    uid,t0,frame=v
    assert 0<=frame<=48 and any(f[0]==uid and f[1]==t0 and t0<=y['t']<t0+f[5] for f in y['flows']),(label,i,v)
   elif tag=='tempo':
    uid,exp,span=v
    assert any(h[0]==uid and h[1]<h[2]==exp and h[3]==.78 and h[4] and math.isclose(exp-h[5],span) for h in y['boost']),(label,i,v,y['boost'])
    assert exp>y['t'] and any(u[0]==uid and u[2]>0 and u[5]==.78 and u[6]==exp for u in y['units'])
   elif tag=='slow':
    uid,exp,span=v
    assert any(h[0]==uid and h[1]<h[2]==exp and h[3] and math.isclose(exp-h[4],span) for h in y['slows']),(label,i,v,y['slows'])
    assert exp>y['t'] and any(u[0]==uid and u[2]>0 and u[7]>=exp for u in y['units'])
   else:raise AssertionError(tag)
   C[tag]+=1
 end=bb[-1]
 boost=[x for x in end['boost'] if x[1]<x[2] and x[4]]
 slow=[x for x in end['slows'] if x[1]<x[2] and x[3]]
 assert len(boost)<=4 and len(slow)<=4
 assert len({x[0] for x in boost})==len(boost) and len({x[0] for x in slow})==len(slow)
 assert all(x[0]!=1 and x[3]==.78 and math.isclose(x[2]-x[5],2.4) for x in boost)
 assert all(math.isclose(x[2]-x[4],.75 if kind=='boss' and x[0]==2 else 1.5) for x in slow)
 tags={x[0] for y in bb for x in y['draws']}
 if kind in ('full','lite','boss'):
  assert len(boost)==4 and len(slow)==4,(label,boost,slow)
  if not quick:assert tags=={'wind','tempo','slow'},(label,tags)
 if kind in ('immune','gate','priorSlow','enemyEscape'):assert 2 not in [x[0] for x in slow],(label,slow)
 if kind=='priorTempo':assert 10 not in [x[0] for x in boost],(label,boost)
 if kind in ('normal','empty','stun','death'):assert not boost and not slow and not tags,(label,boost,slow,tags)
 if kind=='normal':assert end['norm'],(label,end['norm'])
 assert not end['hits'],(label,end['hits'])
 print(label,'PASS','tempo=',[x[0] for x in boost],'yavaş=',[x[0] for x in slow],'çizim=',sorted(tags))
print(len(A),'eşli kontrol',dict(C))
