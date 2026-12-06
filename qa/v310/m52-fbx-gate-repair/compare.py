import sys,json,math,collections
from pathlib import Path
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
quick='--mechanics-only' in sys.argv;assert A and len(A)==len(B)
C=collections.Counter()
for a,b in zip(A,B):
 label=a['label'];kind=label.rsplit('-',1)[1];team=label.split('-')[2];assert label==b['label'] and a['init']==b['init']
 aa,bb=a['trace'],b['trace'];assert len(aa)==len(bb) and len(aa) in (54,78,108)
 for i,(x,y) in enumerate(zip(aa,bb)):
  K=('fk','poses','draws');assert {k:v for k,v in x.items() if k not in K}=={k:v for k,v in y.items() if k not in K},(label,i)
  assert not x['draws'] and not y['errors']
  C['steps']+=1
  for tag,*v in set(map(tuple,y['draws'])):
   if tag=='work':
    uid,q=v;assert uid==1 and 0<=q<=90 and y['phase'] in (1,2) and kind not in ('normal','lite','empty','already','death'),(label,i,v)
   elif tag=='repair':
    actual,t,delta,lane=v
    assert actual==team and lane==int(label.split('-')[1]) and delta>0 and 0<=y['t']-t<.74
    assert any(z[1]-z[0]==delta and z[4] and z[5]==t for z in y['rep']),(label,i,v)
   elif tag=='ward':
    uid,end,before,amount=v
    assert before<amount and end>y['t'] and any(z[:4]==[uid,before,amount,end] for z in y['walls']),(label,i,v)
    assert any(u[0]==uid and u[2]>0 and u[3]>0 and u[5]==end for u in y['units'])
   else:raise AssertionError(tag)
   C[tag]+=1
 end=bb[-1];rep=end['rep'];walls=end['walls'];delta=sum(z[1]-z[0] for z in rep)
 tags={x[0] for y in bb for x in y['draws']}
 if kind in ('repair','cap','filled'):
  assert len(rep)==1 and rep[0][3]==1111 and not walls,(label,rep,walls)
  assert delta=={'repair':1111,'cap':49,'filled':0}[kind],(label,rep)
  assert rep[0][4]==(kind!='filled')
  assert rep[0][1]<=rep[0][2]
  if not quick:assert ('repair'in tags)==(delta>0) and 'ward' not in tags
 elif kind in ('full','lite','origin','strong','consume','expiry'):
  assert not rep and len(walls)==1,(label,rep,walls)
  q=walls[0]
  if kind=='strong':assert q[1:3]==[480,480],(label,walls)
  else:assert q[1:3]==[0,256] and math.isclose(q[3]-q[4],3),(label,walls)
  if not quick:assert ('ward'in tags)==(kind!='strong') and 'repair' not in tags
 else:
  assert not rep and not walls and not tags&{'ward','repair'},(label,rep,walls,tags)
 if kind in ('consume','expiry'):
  uid,start,amount,until,t0=walls[0]
  assert not any(x[0]==uid and x[3]>0 for x in end['units'])
  if kind=='consume':
   c0,c1=end['consume']
   assert c0[0]==c1[0]==uid and c0[2]==c0[3] and c0[4]-c0[5]==60 and c0[6]==0,(label,c0)
   assert c1[5]==0 and c1[6]>0 and c1[2]>c1[3] and c1[7]<until,(label,c1)
   assert not any(x[0]=='ward' for y in bb if y['t']>c1[7] for x in y['draws'])
  else:
   assert not end['consume'] and end['t']>=until
   assert not any(x[0]=='ward' for y in bb if y['t']>=until for x in y['draws'])
 if kind=='normal':assert end['norm'],(label,end['norm'])
 if kind=='lite':assert 'work' not in tags
 if not quick and kind in ('repair','full'):
  assert len({x[2] for y in bb for x in y['draws'] if x[0]=='work'})>=10
 assert not end['hits'],(label,end['hits'])
 print(label,'PASS','portal HP +=',delta,'kalkan=',[x[:3] for x in walls],'çizim=',sorted(tags))
print(len(A),'eşli kontrol',dict(C))
