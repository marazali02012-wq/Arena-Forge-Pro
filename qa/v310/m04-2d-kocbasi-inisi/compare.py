import json, math, hashlib
from pathlib import Path
B,C=[json.loads((Path(r)/'results.json').read_text()) for r in ('base','try')]
assert len(B)==len(C)==8
report=[]
def mech(r): return {k:v for k,v in r.items() if k not in ['tiles','poseFrame','poseState','tilt','poseDY','vis']}
for a,b in zip(B,C):
 x,y=a['trace'],b['trace'];d=b['label']; assert a['init']==b['init'] and a['errors']==b['errors']==[]
 assert list(map(mech,x))==list(map(mech,y)), (d,'mechanical divergence')
 pts=[(t,k) for t in y if t['phase']==2 and abs(t['tilt'])>.015 for k in t['tiles'] if k['state']==t['poseState'] and k['frame']==t['poseFrame'] and abs(k['tilt'])>.015]
 assert len(pts)>=7,(d,len(pts))
 facing=1 if 'ally' in d else -1
 assert all(abs(k['tilt']+t['tilt'])<.025 for t,k in pts)
 assert len({(k['state'],k['frame']) for t,k in pts})>=3
 prep=[r for r in y if r['phase']==1 and r['poseFrame']==4]
 land=[r for r in y if r['phase']==3 and r['poseFrame']==4]
 assert prep and land
 assert all(abs(t['vis']['y']-t['vis']['ground'])<2.5 for t in prep+land if t['vis'])
 h=next(t for t in y if t['hits']);tr=next(t['travel'] for t in y if t['travel'])
 report.append({'case':d,'ticks':len(y),'original_art_draws_during_tilt':len(pts),'air_tilt_degrees':[round(min(t['tilt'] for t,k in pts)*180/math.pi,2),round(max(t['tilt'] for t,k in pts)*180/math.pi,2)],'jump_motion_seconds':round(tr['end']-tr['start'],3),'hit_count':len(h['hits']),'hp_changes':[[v['uid'],v['before']-v['after']] for v in h['hits']]})
p={'candidate_sha256':hashlib.sha256(Path('candidate.html').read_bytes()).hexdigest(),'cases':report}
Path('m04-results.json').write_text(json.dumps(p,indent=2)+'\n')
print(p)
