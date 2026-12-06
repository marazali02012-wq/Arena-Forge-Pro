import sys,json,math,collections
from pathlib import Path
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
quick='--mechanics-only' in sys.argv;assert A and len(A)==len(B)
C=collections.Counter()
for a,b in zip(A,B):
 label=a['label'];_,lane,team,kind=label.split('-');lane=int(lane);assert label==b['label'] and a['init']==b['init']
 aa,bb=a['trace'],b['trace'];assert len(aa)==len(bb) and len(aa) in (54,78)
 for i,(x,y) in enumerate(zip(aa,bb)):
  K=('fk','poses','draws');assert {k:v for k,v in x.items() if k not in K}=={k:v for k,v in y.items() if k not in K},(label,i)
  assert not x['draws'] and not y['errors']
  C['steps']+=1
  for tag,*v in set(map(tuple,y['draws'])):
   if tag=='cast':
    uid,t0,f,l=v
    assert uid==1 and l==lane and 0<=f<=56 and any(z[0]==uid and z[1]==t0 and z[2]==l and 0<=y['t']-t0<z[-1] for z in y['flows']),(label,i,v,y['flows'])
   elif tag=='pull':
    uid,from_uid,t0,end,pos,frame,l=v
    assert from_uid==1 and l==lane and 0<=frame<=56 and t0<=y['t']<=end+1e-8 and math.isclose(end-t0,.28)
    assert any(z[0]==uid and z[4] and z[5]==t0 for z in y['pulls'])
    assert any(u[0]==uid and u[2]>0 and u[4]==l and u[5]==end and u[1]==pos for u in y['units']),(label,i,v)
   else:raise AssertionError(tag)
   C[tag]+=1
 end=bb[-1];pull=end['pulls'];successful=[x for x in pull if x[4]];delay=end['delays'];tags={x[0] for y in bb for x in y['draws']}
 complete=kind in ('full','lite','boss','immune','barrier')
 cancel=kind in ('midEscape','midStun')
 if complete or cancel:
  uid=3 if kind in ('boss','immune','barrier') else 2
  assert len(successful)==1 and successful[0][0]==uid,(label,pull)
  p=successful[0];assert math.isclose(abs(p[1]-p[2]),.063) and p[3]==.28,(label,p)
  x=next(u[1] for u in end['units'] if u[0]==uid)
  if complete:assert math.isclose(x,p[2]) and len(delay)==1 and delay[0][0]==uid and delay[0][1]==.32,(label,x,p,delay)
  else:assert min(p[1],p[2])<x<max(p[1],p[2]) and not delay,(label,x,p,delay)
  if not quick:assert tags=={'cast','pull'},(label,tags)
 elif kind=='gate':
  assert len(pull)==1 and pull[0][0]==2 and not pull[0][4] and not delay
  if not quick:assert tags=={'cast'}
 else:
  assert not successful and not delay and 'pull' not in tags,(label,pull,delay,tags)
 if kind in ('normal','death','stun','empty','near'):
  assert not end['flows'] and not tags,(label,end['flows'],tags)
 if kind=='normal':assert end['norm'],(label,end['norm'])
 assert not end['hits'],(label,end['hits'])
 print(label,'PASS','çekiş=',[(x[0],round(abs(x[1]-x[2]),5)) for x in successful],'gecikme=',[x[1] for x in delay],'çizim=',sorted(tags))
print(len(A),'eşli kontrol',dict(C))
