from pathlib import Path
from collections import Counter
import json,math
modes={'full':8,'lite':6,'normal':8,'stun':6,'none':6,'self':2,'strong':2,'break':6}
out={}
for key,n in modes.items():
 a,b=(json.loads(Path(f'/tmp/m21-{side}-{key}/results.json').read_text()) for side in ('base','v4'))
 assert len(a)==len(b)==n,(key,len(a),len(b))
 c=Counter()
 for old,new in zip(a,b):
  assert old['label']==new['label'] and not (old['errors'] or new['errors'])
  assert len(old['trace'])==len(new['trace'])
  had=set()
  for p,q in zip(old['trace'],new['trace']):
   for k in ('byId','hp','absorb','wardUntil','incoming','t','x','p','prog','lane','normal','hits','events','errors'):
    assert p[k]==q[k],(key,old['label'],p['t'],k,p[k],q[k])
   V,W=p['shots21'],q['shots21']
   c['frames']+=1
   c['original_domes']+=len(V.get('domes',[]));c['candidate_domes']+=len(W.get('domes',[]))
   c['original_sheet26']+=V.get('sheet',0);c['candidate_sheet26']+=W.get('sheet',0)
   c['old_max_width_px']=max(c['old_max_width_px'],*(d[2] for d in V.get('domes',[])),0)
   c['new_max_width_px']=max(c['new_max_width_px'],*(d[2] for d in W.get('domes',[])),0)
   c['poses']+=q['pose'] is not None
   c['links']+=bool(W.get('link'))
   c['old_title_frames']+=bool(p['overlap'] or p['titleClash']);c['new_title_frames']+=bool(q['overlap'] or q['titleClash'])
   if W.get('link'):assert W['link']==(1 if key=='self' else 7)
   if key=='break' and q['incoming'] and q['incoming']['new']==0:assert not W.get('sheet'),(key,new['label'],q['t'])
   if key in ('none','stun','normal'):assert not W.get('link')
   if key=='lite':assert q['pose'] is None
  z=new['trace'][-1];c['cases']+=1;c['normal']+=len(z['normal']);c['support']+=len(z['events'])
  if key=='full':
   assert any(q['shots21'].get('link')==7 for q in new['trace'])
   assert all(not t[6] and not t[7] for t in z['byId'])
  if key=='normal':assert any(q['pose'] for q in new['trace'])
 if key=='full':
  assert c['new_max_width_px']<c['old_max_width_px']*.78
  assert c['candidate_sheet26']<c['original_sheet26']
 out[key]={k:round(v,4) for k,v in c.items()}
Path('results-proof.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
