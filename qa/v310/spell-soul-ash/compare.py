from pathlib import Path
import json
scenarios=ticks=canvas=initial=later=wave=0
for q in ['normal','low']:
 a,b=[json.loads((Path(f'{q}-{v}')/'result.json').read_text()) for v in ['old','new']]
 assert a['low']==b['low']==(q=='low')
 assert len(a['rows'])==len(b['rows'])==23
 for ar,br in zip(a['rows'],b['rows']):
  assert ar['key']==br['key'];assert len(ar['tr'])==len(br['tr'])==192
  scenarios+=1
  for x,y in zip(ar['tr'],br['tr']):
   ticks+=1;canvas+=y['render'];wave+=y['wave'];later+=y['stamps']
   for k in x:
    if k not in ['stamps','geom','original','onset']:assert x[k]==y[k],(q,ar['key'],k,x,y)
   assert x['onset']==y['onset']+y['stamps']
   if not y['stamps']:
    assert x['original']==y['original'],(q,ar['key'],x['now'])
    initial+=y['onset']
print(json.dumps(dict(paired_scenarios=scenarios,paired_ticks=ticks,paired_canvas_frames=canvas,original_unmodified_only_draws=initial,new_soul_ash_draws=later,unchanged_other_wave_draws=wave),indent=2))
