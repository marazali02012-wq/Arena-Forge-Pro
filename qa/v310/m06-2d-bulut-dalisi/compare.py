import json,hashlib
from pathlib import Path
B,C=[json.loads((Path(v)/'traces.json').read_text()) for v in ('base','try')]
assert len(B)==len(C)==11
def game(row):return {k:v for k,v in row.items() if k not in ('rendered','renderX','renderDY','dx','actualState','frame','drawFace','painted','rx')}
summary=[]
for a,b in zip(B,C):
 assert a['label']==b['label'] and a['init']==b['init'] and a['errors']==b['errors']==[]
 x,y=a['trace'],b['trace'];assert list(map(game,x))==list(map(game,y)),b['label']
 j=next((i for i,t in enumerate(y) if t['hits']),None)
 h=y[j] if j is not None else None
 summary.append({'case':b['label'],'duration_steps':len(y),'damage':y[-1]['hits'],'air_tick_count':sum(r['air'] for r in y),'max_visual_advance_px':round(max(abs(t['dx']) for t in y),2),'landing_jump_old_px':round(abs(x[j]['renderX']-x[j-1]['renderX']),2) if h else None,'landing_jump_new_px':round(abs(h['renderX']-y[j-1]['renderX']),2) if h else None,'impact_frame':h['painted'] if h else None,'reaction':h['rx'][0] if h else None})
Path('results.json').write_text(json.dumps({'candidate_sha256':hashlib.sha256(Path('candidate.html').read_bytes()).hexdigest(),'cases':summary},indent=2)+'\n')
print('11 matched controlled battles; mechanics equal',summary[2])
