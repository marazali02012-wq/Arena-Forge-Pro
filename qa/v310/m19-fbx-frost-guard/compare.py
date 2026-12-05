from pathlib import Path
from collections import Counter
import json
modes={'full':8,'lite':6,'normal':8,'stun':6,'break':6}
out={}
for k,n in modes.items():
 a,b=(json.loads(Path(f'/tmp/m19-{o}-{k}/results.json').read_text()) for o in ('base','final'))
 assert len(a)==len(b)==n,k
 c=Counter()
 for x,y in zip(a,b):
  assert x['label']==y['label'] and not (x['errors'] or y['errors'])
  assert len(x['trace'])==len(y['trace'])
  for p,q in zip(x['trace'],y['trace']):
   if q['visual'].get('dome') and q['domeT']>0:
    assert not q['visual'].get('sheet'),(k,y['label'],q['t'],'duplicate despite ready atlas')
   if q['visual'].get('sheet') and not q['visual'].get('dome'):c['fallback_frames']+=1
   if k=='break' and q['incoming'] and q['absorb']<=0:assert not q['visual'].get('sheet'),(k,y['label'],q['t'],'backup ghost after break')
   for key in ('byId','hp','absorb','wardUntil','incoming','t','x','p','prog','lane','normal','hits','events','errors','domeT','broken'):
    assert p[key]==q[key],(k,y['label'],p['t'],key,p[key],q[key])
   c['frames']+=1;c['pose_frames']+=q['pose'] is not None
   c['lock_frames']+=q['visual'].get('lock',0)
   c['original_dome']+=p['visual'].get('dome',0);c['final_dome']+=q['visual'].get('dome',0)
   c['old_double_dome']+=p['visual'].get('sheet',0);c['final_backup_dome']+=q['visual'].get('sheet',0)
   c['old_label_clashes']+=p['titleClash'];c['new_label_clashes']+=q['titleClash']
   if k=='lite':assert not q['visual'].get('lock') and not q['pose']
  c['cases']+=1;c['damage_contacts']+=len(y['trace'][-1]['hits']);c['normal_contacts']+=len(y['trace'][-1]['normal'])
  if k in ('full','break'):assert any(q['visual'].get('lock') for q in y['trace'])
  if k=='normal':assert any(q['pose'] for q in y['trace'])
 if k=='full':
  assert c['original_dome']>0 and c['final_dome']>0
  assert c['final_backup_dome']<=c['fallback_frames'] and c['final_backup_dome']<c['old_double_dome']
 out[k]=dict(c)
Path('results-proof.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
