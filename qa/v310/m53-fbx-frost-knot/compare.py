import sys,json,math,collections
from pathlib import Path
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
quick='--mechanics-only' in sys.argv;assert A and len(A)==len(B)
C=collections.Counter()
for a,b in zip(A,B):
 label=a['label'];kind=label.rsplit('-',1)[1];assert label==b['label'] and a['init']==b['init']
 aa,bb=a['trace'],b['trace'];assert len(aa)==len(bb) and len(aa) in (54,78)
 for i,(x,y) in enumerate(zip(aa,bb)):
  K=('fk','poses','draws');assert {k:v for k,v in x.items() if k not in K}=={k:v for k,v in y.items() if k not in K},(label,i)
  assert not x['draws'] and not y['errors']
  C['steps']+=1
  for tag,*v in set(map(tuple,y['draws'])):
   if tag=='thread':
    uid,t0,frame=v;assert uid==1 and 0<=frame<=57
    assert any(z[0]==uid and z[1]==t0 and 0<=y['t']-t0<z[-1] for z in y['flows']),(label,i,v,y['flows'])
   elif tag=='knot':
    uid,t0,end=v
    assert t0<=y['t']<end and any(z==[uid,t0,end,True] for z in y['roots'])
    assert any(u[0]==uid and u[2]>0 and u[5]==end and u[4]==int(label.split('-')[1]) for u in y['units']),(label,i,v)
   else:raise AssertionError(tag)
   C[tag]+=1
 end=bb[-1];r=[x for x in end['roots'] if x[-1]];tags={x[0] for y in bb for x in y['draws']}
 assert not end['hits'],(label,end['hits'])
 if kind in ('full','lite','boss','barrier','origin'):
  uid=3 if kind=='barrier' else 2
  assert len(r)==1 and r[0][0]==uid,(label,r)
  assert math.isclose(r[0][2]-r[0][1],.4725 if kind=='boss' else 1.05),(label,r)
  if not quick:assert tags=={'thread','knot'},(label,tags)
 elif kind in ('normal','death','stun','empty'):
  assert not r and not tags and not end['flows'],(label,r,tags)
 else:
  assert not r and 'knot' not in tags,(label,r,tags)
  if not quick:assert 'thread' in tags,(label,tags)
 if kind=='normal':assert end['norm'],(label,end['norm'])
 print(label,'PASS','kök=',[(x[0],round(x[2]-x[1],4)) for x in r],'atış=',len(end['flows']),'çizim=',sorted(tags))
print(len(A),'eşli kontrol',dict(C))
