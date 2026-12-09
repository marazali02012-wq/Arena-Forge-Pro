from pathlib import Path
import json,math
a,b=(json.loads(Path('v2-'+z,'results.json').read_text()) for z in ['before','after'])
assert len(a['rows'])==len(b['rows'])==18 and not a['errors'] and not b['errors']
assert Path('v2-before.exit').read_text().strip()==Path('v2-after.exit').read_text().strip()=='0'
want={'tower','campaign','sky','dark'}
rows=[]
for x,y in zip(a['rows'],b['rows']):
 strip=lambda q:{k:v for k,v in q.items() if k not in ('poseSample','after')}
 def pose(q):return {k:v for k,v in q.items() if k not in ('smallPaint','shift')}
 assert strip(x)==strip(y),(x['width'],x['start']['mode'])
 assert pose(x.get('after',{}))==pose(y.get('after',{}))
 ps,qs=x.get('poseSample',[]),y.get('poseSample',[])
 assert len(ps)==len(qs)
 assert all(pose(u)==pose(v) for u,v in zip(ps,qs))
 peak=max([0]+[abs(v['shift']) for v in qs])
 changed=[(u,v) for u,v in zip(ps,qs) if abs(v['shift'])>.01]
 if x['start']['mode'] in want:
  assert peak>6 and peak<10,(y['start']['mode'],peak)
  pxs=[abs(u['smallPaint']-v['smallPaint']) for u,v in changed if isinstance(u['smallPaint'],(int,float)) and isinstance(v['smallPaint'],(int,float))]
  assert pxs and max(pxs)>6,pxs
 else:assert peak==0,(y['start']['mode'],peak)
 rows.append({'width':y['width'],'mode':y['start']['mode'],'boss':y['start']['key'],'draw_only_shift_px':round(peak,3),'contact_samples':len(changed),'position_damage_results_equal':True,'normal_hp_loss':[s['loss'] for s in y.get('normal',[])],'special_hp_loss':[s['loss'] for s in y.get('special',[])]})
Path('SONUC.json').write_text(json.dumps({'base':a['sha'],'candidate':b['sha'],'rows':rows},indent=2)+'\n')
for r in rows:
 if r['draw_only_shift_px']:print(r['width'],r['mode'],r['draw_only_shift_px'],r['contact_samples'])
