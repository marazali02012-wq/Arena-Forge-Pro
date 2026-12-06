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
   if tag=='lantern':
    uid,f=v
    assert uid==1 and 0<=f<=63 and y['phase'] in (1,2) and kind not in ('normal','lite','empty','death'),(label,i,v)
   elif tag=='heal':
    uid,t,h,primary=v
    assert h>0 and t<=y['t']<t+.79 and uid!=1
    assert any(k[0]==uid and math.isclose(k[3]-k[2],h) and math.isclose(k[1],210 if primary else 105) and k[-1]==t for k in y['heals']),(label,i,v,y['heals'])
   else:raise AssertionError(tag)
   C[tag]+=1
 end=bb[-1];heals=end['heals'];by={h[0]:round(h[3]-h[2],6) for h in heals}
 tags={x[0] for y in bb for x in y['draws']}
 expected={'full':{10:210,11:105,12:105},'lite':{10:210,11:105,12:105},'one':{10:210},'poison':{10:210,11:73.5,12:105},'origin':{10:210,11:105,12:105}}
 if kind in expected:assert by==expected[kind],(label,by)
 if kind in ('normal','empty','stun','death','allEscape'):assert not by and 'heal' not in tags,(label,by,tags)
 if kind=='refill':assert by=={11:105,12:105},(label,by)
 if kind=='escape':assert by=={11:210,12:105},(label,by)
 if kind=='normal':assert end['norm'],(label,end['norm'])
 assert not end['hits'],(label,end['hits'])
 if not quick:
  assert {x[1] for y in bb for x in y['draws'] if x[0]=='heal'}==by.keys(),(label,by,tags)
  if kind=='full':assert len({x[2] for y in bb for x in y['draws'] if x[0]=='lantern'})>=12,(label,tags)
 print(label,'PASS','gerçek şifa=',by,'çizim=',sorted(tags))
print(len(A),'eşli kontrol',dict(C))
