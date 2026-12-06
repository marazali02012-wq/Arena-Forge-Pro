import sys,json,math
from pathlib import Path
o,n=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]];fast='--mechanics-only' in sys.argv
assert len(o)==len(n)>0
def core(z):return {k:v for k,v in z.items() if k not in ('poses','draws','fk')}
count=0
for a,b in zip(o,n):
 tag=b['label'];k=tag.split('-')[-1];assert a['label']==tag and a['init']==b['init'] and len(a['trace'])==len(b['trace']),tag
 tr=b['trace'];t=tr[-1];marks=set()
 for i,(x,y) in enumerate(zip(a['trace'],tr)):
  assert core(x)==core(y),(tag,i,[z for z in core(x) if core(x)[z]!=core(y)[z]])
  for typ,v,at in y['draws']:
   if typ=='hit':
    assert any(f[1]=='ability_burst' and f[2]==v and f[3]==at for f in y['fx']) and any(h[-1]==at and (h[3]<h[2] or h[5]<h[4]) for h in y['hits']),(tag,i,y['draws'])
   else:
    z=next(u for u in y['units'] if u[0]==v)
    assert z[2]>0 and z[4]>y['t'] and z[5] in (.18,.065) and .60<=y['t']-at<2.25,(tag,i,z)
   marks.add(typ)
 count+=len(tr);hits=[(h[0],h[2]-h[3],h[4]-h[5],h[6]) for h in t['hits']]
 seal=[f for z in tr for f in z['fx'] if f[1]=='arcane_seal']
 if k in ('full','lite','boss'):
  assert len(hits)==1 and hits[0][0]==6 and len({f[0] for f in seal})==1,(tag,hits,seal)
  x=next(x for x in tr if x['t']>=seal[0][3]);v=next(u for u in x['units'] if u[0]==6)
  assert math.isclose(v[4]-x['t'],2.25,abs_tol=1e-8) and v[5]==(.065 if k=='boss' else .18),(tag,v)
  assert .129<=hits[0][3]-seal[0][3]<=.165,(tag,hits,seal[0])
 if k=='full':
  assert hits[0][1]==23,(tag,hits)
  if not fast:
   assert marks=={'hit','seal'} and sum(z['fk'] is not None for z in tr)>20,(tag,marks)
   until=seal[0][3]+2.25
   assert any(z['t']>until for z in tr) and all(not any(f[0]=='seal' for f in z['draws']) for z in tr if z['t']>=until)
 if k in ('normal','stun','absent','death','escape'):
  assert not hits and 'hit' not in marks,(tag,hits,marks)
 if k=='escape':assert seal,tag
 if k=='lateguard':
  assert (not hits or all(h[1]==h[2]==0 for h in hits)) and 'hit' not in marks,(tag,hits,marks)
 if k in ('replace','prior'):assert 'seal' not in marks,(tag,marks)
 if k=='ward':
  assert hits and hits[0][1]==0 and hits[0][2]>0,(tag,hits)
  if not fast:assert 'hit' in marks
 if k=='lite':assert not any(z['fk'] for z in tr)
 print(tag,hits,'seal',seal[0][3] if seal else None,'drawn',sorted(marks))
print(len(n),'paired cases;',count,'identical ticks')
