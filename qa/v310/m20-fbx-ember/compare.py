from pathlib import Path
from collections import Counter
import json
modes={'full':8,'lite':6,'normal':8,'stun':6,'outside':6,'boss':6,'barrier':6}
report={}
for kind,num in modes.items():
 a,b=(json.loads(Path(f'/tmp/m20-{p}-{kind}/results.json').read_text()) for p in ('base','final'))
 assert len(a)==len(b)==num,(kind,len(a),len(b))
 c=Counter()
 for x,y in zip(a,b):
  assert x['label']==y['label'] and x['init']==y['init'] and not (x['errors'] or y['errors'])
  assert len(x['trace'])==len(y['trace'])
  for old,new in zip(x['trace'],y['trace']):
   for k in ('byId','hp','absorb','foeX','altX','t','x','p','prog','lane','normal','hits','events','errors'):
    assert old[k]==new[k],(kind,x['label'],old['t'],k,old[k],new[k])
   c['frames']+=1;c['pose_frames']+=new['pose'] is not None
   c['old_title_overlap_frames']+=bool(old['overlap'] or old['titleClash']);c['new_title_overlap_frames']+=bool(new['overlap'] or new['titleClash'])
   c['faceted_frames']+=bool(new['counts'].get('faces'))
   c['max_faces']=max(c['max_faces'],new['counts'].get('faces',0))
   c['old_atlas_max_px']=max(c['old_atlas_max_px'],round(old['counts'].get('atlas',[0,0])[1],3))
   c['new_atlas_max_px']=max(c['new_atlas_max_px'],round(new['counts'].get('atlas',[0,0])[1],3))
   if kind=='lite':assert not(new['counts'].get('faces') or new['pose'])
   if kind=='outside':assert not(new['counts'].get('faces') or new['pose'])
  q=y['trace'][-1];c['hit']+=len(q['hits']);c['normal']+=len(q['normal']);c['cases']+=1
  if kind in ('full','lite','boss','barrier'):assert all(not u[3] for u in q['byId']),y['label']
  if kind in ('boss','barrier'):
   first=next(z for z in y['trace'] if z['hits'])
   target=next(v for v in first['byId'] if v[0]==2)
   initial=next(v for v in y['trace'][0]['byId'] if v[0]==2)
   assert abs(target[1]-initial[1])<.003
   if kind=='barrier':assert target[3] is None
   else:assert target[3] and abs(target[3][0]-3.36)<.001

  if kind in ('full','boss','barrier'):
   assert any(t['pose'] for t in y['trace']) and c['new_atlas_max_px']<c['old_atlas_max_px']*.68
  if kind=='normal':assert any(t['pose'] for t in y['trace'])
 report[kind]=dict(c)
Path('results-proof.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
