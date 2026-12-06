import json
from pathlib import Path
n=ticks=draws=impact=stamps=wave=0
for q in ['normal','low']:
 a,b=[json.loads((Path(f'{q}-{v}')/'result.json').read_text()) for v in ['old','new']]
 assert a['low']==b['low']==(q=='low')
 if q=='normal':
  # Same exact, dense frame sampling as the candidate's single visual case.
  fresh=json.loads((Path('baseline')/'result.json').read_text())['rows'][0]
  a['rows']=[fresh if r['key']==fresh['key'] else r for r in a['rows']]
 assert len(a['rows'])==len(b['rows'])==25
 for l,r in zip(a['rows'],b['rows']):
  assert l['key']==r['key'] and len(l['tr'])==len(r['tr'])==192
  n+=1
  for x,y in zip(l['tr'],r['tr']):
   ticks+=1;draws+=y['render'];impact+=y['onset'];stamps+=y['stamps'];wave+=y['wave']
   for k in x:
    if k not in ['geom','stamps','cinders']:assert x[k]==y[k],(q,l['key'],k,x,y)
   assert x['cinders']==y['cinders']+y['stamps'],(q,l['key'],x,y)
print(json.dumps(dict(paired_scenarios=n,paired_ticks=ticks,paired_canvas_frames=draws,unchanged_approved_meteor_draws=impact,new_retained_cinder_draws=stamps,unchanged_other_wave_draws=wave),indent=2))
