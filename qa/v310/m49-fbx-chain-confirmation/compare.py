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
  assert not x['draws'] and not x['poses'] and not y['errors']
  C['steps']+=1
  if y['poses']:
   assert y['phase'] in (1,2) and all(all(math.isfinite(v) for v in ar) for ar in y['poses']),(label,i,y['phase'])
   C['hand']+=1
  for tag,*v in set(map(tuple,y['draws'])):
   if tag=='root':
    uid,exp=v
    assert any(h[0]==uid and h[2]==exp for h in y['roots']) and exp>y['t'] and any(u[0]==uid and u[2]>0 and u[5]==exp for u in y['units']),(label,i,v)
    C['root']+=1
   elif tag=='arc':
    fxid,j,confirmed,uid,d,root,suppressed,at=v
    z=next(f for f in y['fx'] if f[0]==fxid)
    assert z[1]=='chain_hop' and z[5]<=y['t']<=z[5]+z[6],(label,i,v,z)
    if confirmed:
     h=y['hits'][j]
     assert h[0]==uid and h[-1]==at and math.isclose(h[2]-h[3],d)
     assert not root or any(c[0]==uid and c[1]==at for c in y['roots'])
     assert suppressed==(not d and not root),(label,i,v)
     C['confirmed']+=1
    else:
     assert uid is None and d==0 and not root and suppressed,(label,i,v)
     C['travel']+=1
   else:raise AssertionError(tag)
 end=bb[-1];hits=end['hits'];roots=end['roots'];d=[h[2]-h[3] for h in hits];u=[h[0] for h in hits]
 counts={'one':[31],'two':[31,22],'immune':[0,22,14,10],'ward':[0,22,14,10],'allimmune':[0,0,0,0],'killfirst':[1,22,14,10],'lateescape':[31],'latekill':[31],'normal':[],'stun':[],'death':[],'nearOnly':[]}
 assert d==counts.get(kind,[31,22,14,10]),(label,u,d,roots)
 assert u==[2,3,31,32][:len(d)]
 wanted=3 if kind in ('immune','blockedroot','killfirst') else 2
 if d and kind!='allimmune':
  assert len(roots)==1 and roots[0][0]==wanted and math.isclose(roots[0][2]-roots[0][1],.27 if kind=='boss' else .6),(label,roots)
 else:assert not roots,(label,roots)
 if kind=='normal':assert end['norm'],(label,end['norm'])
 if kind=='lite':assert not any(y['poses'] for y in bb)
 if not quick:
  tags=[z for y in bb for z in y['draws']]
  assert bool(roots)==any(x[0]=='root' for x in tags),(label,roots)
  assert set(range(len(hits)))=={x[2] for x in tags if x[0]=='arc' and x[3]},(label,hits)
  if kind in ('lateescape','latekill'):assert any(x[0]=='arc' and x[2]==1 and not x[3] and x[7] for x in tags)
  if kind=='full':assert len({tuple(x) for y in bb for x in y['poses']})>=10
 print(label,'PASS','hedef=',u,'hasar=',d,'kök=',[x[0] for x in roots])
print(len(A),'eşli kontrol',dict(C))
