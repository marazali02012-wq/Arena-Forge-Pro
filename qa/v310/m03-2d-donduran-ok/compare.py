from pathlib import Path
import json,math,hashlib
b=json.loads(Path('base/results.json').read_text())['original']
c=json.loads(Path('try/results.json').read_text())['original']
assert len(b)==len(c)==8
report=[]
total=0
def compact(row):return {k:v for k,v in row.items() if k not in ('arrowDraws','flight','pose','vis')}
for x,y in zip(b,c):
 assert x['label']==y['label'] and x['init']==y['init']
 assert not(x['errors'] or y['errors'])
 a,z=x['trace'],y['trace']
 assert list(map(compact,a))==list(map(compact,z)),y['label']+' mechanics changed'
 offsets=[abs(p['y']-q['y']) for t,w in zip(a,z) for p,q in zip(t['vis'],w['vis']) if p is not None and q is not None]
 assert max(offsets)<3.5 and all(p is not None and q is not None and abs(p['x']-q['x'])<1e-8 and abs(p['px']-q['px'])<1e-8 for t,w in zip(a,z) for p,q in zip(t['vis'],w['vis'])), (y['label'],max(offsets))
 assert not any(t['arrowDraws'] for t in a),y['label']
 special=z[-1]['hits']
 hit=next(h for h in special if h['kind']=='skill' and h['after']<h['before'])
 cast=z[-1]['events'][0]
 ticks=[r for i,r in enumerate(z) if i and r['arrowDraws']>z[i-1]['arrowDraws']]
 assert len(ticks)>=5 and max(r['pose'] for r in z)>.85,y['label']+' no visual'
 assert all(cast['t']<=t['t']<hit['time'] and t['flight']['lane']==int(y['label'][-1]) for t in ticks),y['label']
 qs=[t['flight']['q'] for t in ticks]
 assert 0<=qs[0]<=.25 and qs[-1]>.72 and all(p<q for p,q in zip(qs,qs[1:])),qs
 assert all((t['flight']['x']-t['flight']['x0'])*(t['flight']['x1']-t['flight']['x'])>=-1e-8 and t['flight']['length']<=15 for t in ticks)
 total+=len(ticks)
 report.append({'case':y['label'],'battle_ticks':len(z),'projectile_render_ticks':len(ticks),'flight_s':round(hit['time']-cast['t'],4),'damage':hit['before']-hit['after'],'slow_s':1.7,'max_anchor_y_difference_px':round(max(offsets),3),'first_q':qs[0],'last_q':qs[-1]})
out={'candidate':hashlib.sha256(Path('candidate.html').read_bytes()).hexdigest(),'cases':report,'visible_arrow_frames':total}
Path('m03-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
