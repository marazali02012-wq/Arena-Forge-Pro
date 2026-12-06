import json,sys
for file in sys.argv[1:]:
 rows=json.load(open(file))['rows']
 for row in rows:
  name=row['key'];mode=name.split('-',4)[4];t=row['trace'];ops=t[-1]['ops']
  if mode in ('unused','blocked','foreign'):
   assert not any(mesh[4]==1 for s in t for mesh in s['mesh']),name
   print(name,'no birth without consumed token')
  if mode in ('one-slot','cap','natural','duplicate','shared-hit','no-portal','early','cross','dual','refresh'):
   p=next(o for o in ops if o[0]==8)
   copy=[u for u in p[7] if u[7]]
   if mode=='natural':
    assert len(copy)==2 and all(c[8]-20>10 and c[8]-20<10.5 for c in copy)
    end=t[-1];assert all(not u[11] for u in end['tracked'] if u[9]),name
    assert all(any(u[11] for u in r['tracked'] if u[9]) for r in t if 29.5<r['now']<29.8),name
   elif mode=='early':
    assert not any(u[7] for u in next(o for o in ops if o[0]==2)[7]),name
   elif mode=='dual':
    other=next(o for o in ops if o[0]==9);assert len(copy)==len([u for u in other[7] if u[7]])==2
   elif mode=='no-portal':
    assert len(copy)==2 and len({u[3] for u in copy})==2
   print(name,'native units',len(copy),'lanes',[u[3] for u in copy])
