import json,sys
for p in sys.argv[1:]:
 data=json.load(open(p)); rows=data['rows']
 for r in rows:
  key=r['key'];ts=r['trace'];kind=key.split('-')[-1]
  if kind not in ('preview','natural','empty','shield','immune','shiftbefore','move','kill','blocked'):continue
  result=ts[-1]['acts'];m=[(t,k) for t in ts for k in t['mesh']]
  if kind in ('empty','blocked'):
   assert not any(k[4] in (1,2) for t,k in m)
   assert not any(t['zones'][0] or t['zones'][1] for t in ts)
   print(p,key,'no false explosion or zone')
  elif kind in ('preview','natural'):
   a=result[0];lv=int(key.split('-')[2]);t0=a['now']
   assert any(k[4]==1 and t['now']>=t0 for t,k in m)
   assert all(t['now']<t0+.66 and k[6][3]==a['x'] for t,k in m if k[4]==1)
   if lv>=4:
    assert any(n[8]>t0 for n,o in zip(a['after'],a['before']) if n[4]<o[4] and n[2]==a['lane'])
   if lv==7:
    assert any(k[4]==2 for t,k in m)
    assert all(k[6][3]==a['x'] for t,k in m if k[4]==2)
    if kind=='natural':
     near=[t for t in ts if t['render'] and t0+3.70<t['now']<t0+4.]
     end=[t for t in ts if t['render'] and t0+4.<=t['now']<t0+4.35]
     assert near and end and any(k[4]==2 for t in near for k in t['mesh'])
     assert not any(t['zones'][0] or t['zones'][1] or t['mesh'] for t in end)
     print(p,key,'actual 4-sec zone ends',round(end[0]['now'],2))
  elif kind in ('shiftbefore','kill'):
   a=result[0]
   assert a['x']!=a['before'][3][3]
   print(p,key,'leader switched',a['x'])
  elif kind=='move':
   a=result[0]
   assert all(k[6][3]==a['x'] for t,k in m if k[4]!=0)
   print(p,key,'zone stays at hit',a['x'])
