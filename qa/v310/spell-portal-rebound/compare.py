import json,sys
from pathlib import Path
total=0;ticks=0;draws=0;impact=0;wave=0;fallback=0
for q in ['normal','low']:
 a,b=(json.loads((Path(f'{q}-{t}')/'result.json').read_text()) for t in ['old','new'])
 assert a['low']==b['low']==(q=='low')
 assert len(a['rows'])==len(b['rows'])==22
 for l,r in zip(a['rows'],b['rows']):
  assert l['key']==r['key']
  assert len(l['tr'])==len(r['tr'])==192
  total+=1
  for x,y in zip(l['tr'],r['tr']):
   ticks+=1
   for k in x:
    if k not in ['stamps','cinders','geom']: assert x[k]==y[k],(q,l['key'],k,x,y)
   assert x['cinders']==y['cinders']+y['stamps'],(q,l['key'],x,y)
   impact+=y['onset'];wave+=y['stamps'];draws+=int(y['render'])
   fallback+=y['cinders'] if 'mixed' in r['key'] or 'extend' in r['key'] else 0
print(json.dumps(dict(paired_scenarios=total,paired_ticks=ticks,paired_canvas_frames=draws,unchanged_approved_blast_sprite_draws=impact,new_wave_retained_burn_draws=wave,other_burn_draws_in_collision_cases=fallback),indent=2))
