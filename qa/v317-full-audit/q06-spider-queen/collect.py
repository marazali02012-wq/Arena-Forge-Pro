from pathlib import Path
import json
from PIL import Image
a='31e9fc249211984cd65f575fc7142fd15bf7dd89a899341d8de63255fe215d1c'
b='12507864a9495000efebb4b96c3924af2e36dc51fd62e0639a4dafb5f13927fc'
out=[]
for w in (740,800):
 for f,sha in [('natural',a),('fixed',b)]:
  tag=f'{f}-{w}'
  assert Path(tag+'.exit').read_text().strip()=='0'
  data=json.loads(Path(tag,'result.json').read_text())
  assert data['sha256']==sha and len(data['rows'])==1
  r=data['rows'][0];q=r.pop('queen')
  assert not r['errors'] and r['spawn_seen'] and r['attack_visible']
  assert len(r['results'])==1 and r['results'][0]['v']=='win'
  assert r['before']['level']==5 and r['after']['level']==6 and r['after']['wins']==r['before']['wins']+1
  assert q['paint'][0]['ok'] and q['paint'][0]['kind']=='mesh'
  assert {o['from'] for o in q['hits']}=={'queen','ally'} and max(o['pulse'] for o in q['paint'])>0
  assert len({round(o['x'],3) for o in q['paint']})==1
  if f=='fixed': assert not q['labels'] and q['numbers']>0 and q['poisonSamples']>0
  out.append({'variant':tag,'sha256':sha,'first_paint':q['paint'][0],
   'hits':len(q['hits']),'status_labels':q.get('labels'),'damage_number_events':q.get('numbers'),
   'poison_actor_frames':q.get('poisonSamples'),'web_actor_frames':q.get('webSamples'),
   'spawned_stationary':True,**r})
Path('SONUC.json').write_text(json.dumps({'rows':out},ensure_ascii=False,indent=1)+'\n')
sheet=Image.new('RGB',(700,314))
for i,p in enumerate(('natural','fixed')):
 for j,w in enumerate((740,800)):
  frame=Image.open(f'{p}-{w}/{w}-attack.png').resize((350,157))
  sheet.paste(frame,(350*i,157*j))
sheet.save('KRALICE.webp',quality=64)
