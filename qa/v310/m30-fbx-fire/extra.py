from pathlib import Path
import json,sys
A,B=[json.loads(Path(f).read_text()) for f in sys.argv[1:3]]
assert len(A)==len(B)==4
for a,b in zip(A,B):
 l=a['label'];assert l==b['label'] and len(a['trace'])==len(b['trace'])==90
 for x,y in zip(a['trace'],b['trace']):
  for k in ('t','phase','units','hits','burn','norm','errors','sheet','fx'): assert x[k]==y[k],(l,k)
 st=b['trace']
 if l.endswith('full'):
  for id in (2,5,6):
   def d(row):return next(u[6] for u in row['units'] if u[0]==id)
   had=next(k for k in st if d(k)); until=d(had)[0][2]
   assert abs(until-had['t']-2)<1e-6 and not d(st[-1])
   assert all(not d(k) for k in st if k['t']>=until+1e-6)
  assert sum(bool(x['fk']) for x in st)>=24 and any(x['sheet'] for x in st)
 else:
  assert all(not x['draws'] and not x['fk'] for x in st)
  end={u[0]:u[2] for u in st[-1]['units']}
  assert 1 not in end and [end[i] for i in (2,5,6)]==[1486]*3 and [end[i] for i in (3,4,7)]==[1500]*3
print('4 extra matches / 360 identical ticks: burns expire, ash death independently hits three, actual FK sampled; full #5 FX packets match')
