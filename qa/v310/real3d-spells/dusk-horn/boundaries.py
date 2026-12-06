import json,sys
for file in sys.argv[1:]:
 a=json.load(open(file))
 for row in a['rows']:
  t=row['trace'];case=row['key'];kind=case.split('-')[-1];meta=t[-1]
  if kind in ['empty','prior','blocked']:
   assert not any(k[4] in (1,2) for v in t for k in v['mesh']),case
   print(case,'no fake impact')
  if kind=='defer':
   assert meta['acts'][0]['queued']>0
   assert any(k[4]==2 for v in t for k in v['mesh'])
   assert all(0.035-1e-9<=m[4]<=.965+1e-9 for m in meta['pushes'])
   print(case,'actual deferred movement',meta['acts'][0]['queued'],len(meta['pushes']))
  if kind in ('edge','barrier','kill'):
   assert not any(x[0]==11 for x in meta['pushes']),case
   if kind in ('edge','barrier'):
    assert any(x[0]!=11 for x in meta['pushes']),case
   print(case,'primary stationary, other pushes',len(meta['pushes']))
