from pathlib import Path
import json,math,os
rows=[];pose=0;maxerr=0
for case in ('','-normal','-range','-stun','-shield','-lite'):
 a,b=(json.loads(Path(d+case,'results.json').read_text()) for d in ('before','after'))
 assert len(a)==len(b)==(16 if not case else 8 if case=='-normal' else 6),case
 row={'mode':case[1:] or 'three-target cleave','pairs':len(a),'ticks':0,'normal':0,'special':0,'titleBefore':0,'titleAfter':0,'sweepFrames':0,'normalFrames':0,'contactFrames':0}
 for x,y in zip(a,b):
  assert x['label']==y['label'];tr=y['trace'];assert len(x['trace'])==len(tr)
  row['normal']+=len(tr[-1]['normal']);row['special']+=len(tr[-1]['hits'])
  if case=='-normal':
   assert any(not m[5] for v in tr for m in v['rendered']) and not any(v['chips'] for v in tr)
  if case in ('-range','-stun','-lite'):
   assert all(not v['rendered'] and not v['chips'] for v in tr),x['label']
  if case in ('','-shield'):
   assert any(m[5] for v in tr for m in v['rendered'])
   assert any(len(v['chips'])==3 for v in tr)
  for v,w in zip(x['trace'],tr):
   for key in ('hp','absorb','foeX','altX','byId','t','x','p','prog','lane','normal','hits','events','errors'):
    assert v[key]==w[key],(case,x['label'],key,v[key],w[key])
   row['ticks']+=1;pose+=bool(w['pose'])
   assert w['rig']==2044
   if w['ends']:
    d=math.dist(*w['ends'])/abs(w['scale']);z=abs(d-math.hypot(50,22))
    assert z<.04,z
    maxerr=max(z,maxerr)
   row['titleBefore']+=bool(v['overlap'] or v['titleClash'])
   row['titleAfter']+=bool(w['overlap'] or w['titleClash'])
   row['sweepFrames']+=any(m[5] for m in w['rendered'])
   row['normalFrames']+=any(not m[5] for m in w['rendered'])
   row['contactFrames']+=bool(w['chips'])
  if not case:
   i=next(i for i,v in enumerate(tr) if len(v['hits'])==3)
   pa={k:(z,h) for k,z,h in tr[i-1]['byId']};qa={k:(z,h) for k,z,h in tr[i]['byId']}
   assert all(abs(abs(pa[k][0]-qa[k][0])-.016)<.0001 and pa[k][1]-qa[k][1]==19 for k in (2,3,5))
   assert all(pa[k]==qa[k] for k in (4,6,7))
 rows.append(row)
assert pose>0
Path('results.json').write_text(json.dumps({'matrix':rows,'fbx_pose_ticks':pose,'axe_atlas_pixels':2044,'max_rigid_error_atlas_px':maxerr},indent=2)+'\n')
print(json.dumps(rows))
