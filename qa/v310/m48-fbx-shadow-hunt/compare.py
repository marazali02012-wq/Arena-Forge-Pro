import sys,json,math,collections
from pathlib import Path
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
fast='--mechanics-only' in sys.argv
assert len(A)==len(B) and A
C=collections.Counter()
for a,b in zip(A,B):
 label=a['label'];kind=label.rsplit('-',1)[1];assert label==b['label'] and a['init']==b['init']
 aa,bb=a['trace'],b['trace'];assert len(aa)==len(bb) and len(aa) in (54,78)
 for i,(x,y) in enumerate(zip(aa,bb)):
  assert {k:v for k,v in x.items() if k not in ('fk','poses','draws')}=={k:v for k,v in y.items() if k not in ('fk','poses','draws')},(label,i)
  assert not y['errors'] and not x['draws'] and x['fk'] is None
  C['steps']+=1
  if y['fk']:
   assert y['phase'] in (1,2,3)
   C['fbx']+=1
  for tag,d,g,ex,uid,fxid,xpos in set(map(tuple,y['draws'])):
   assert tag=='hunt' and uid==2 and isinstance(ex,bool),(label,i,tag,uid)
   matching=[f for f in y['fx'] if f[0]==fxid and f[1]=='shadow_dash' and f[5]<=y['t']<=f[5]+f[6]]
   assert matching,(label,i,fxid,y['fx'])
   f=matching[0]
   hits=[h for h in y['hits'] if h[0]==uid and h[-1]==f[5]]
   assert len(hits)==1 and math.isclose(hits[0][2]-hits[0][3],d),(label,i,d,hits)
   if g:
    assert ex and d>0 and any(h[0]==1 and math.isclose(h[3]-h[2],g) and h[-1]==f[5] for h in y['heals']),(label,i,g,y['heals'])
   C['draw']+=1
   if g:C['drain']+=1
 end=bb[-1];hits=end['hits'];heal=end['heals'];delta=round(sum(h[2]-h[3] for h in hits),4);gain=round(sum(h[3]-h[2] for h in heal),4)
 draws=[z for y in bb for z in y['draws']]
 if kind in ('full','lite','fullhp','threshold','ward','immune','fragile','range','barrier'):
  value={'full':39,'lite':39,'fullhp':39,'threshold':24,'ward':0,'immune':0,'fragile':1,'range':39,'barrier':39}[kind]
  assert delta==value and bool(hits),(label,delta,hits)
  if kind in ('full','lite','range','barrier'):assert gain==17.55,(label,gain)
  if kind in ('fullhp','threshold','ward','immune'):assert not gain,(label,gain)
  if kind=='fragile':assert gain==.45,(label,gain)
  if not fast:assert draws and any(x[2]>0 for x in draws)==(gain>0),(label,draws[:1])
 if kind in ('escape','origin','absent','normal','stun','death'):
  assert not any(x[2]>0 for x in draws) and not gain,(label,gain)
 if kind in ('escape','origin','absent','normal','stun','death'):assert not hits and not draws,(label,hits,draws[:1])
 if kind=='normal':assert end['norm'],(label,end['norm'])
 if kind=='lite':assert all(not y['fk'] for y in bb)
 if kind=='full' and not fast:assert len({tuple(y['fk']) for y in bb if y['fk']})>=8,(label,bb[10]['fk'])
 print(label,'PASS hasar=',delta,'şifa=',gain,'temas=',len(hits),'çizim=',len(draws))
print(len(A),'eşli kontrol',dict(C))
