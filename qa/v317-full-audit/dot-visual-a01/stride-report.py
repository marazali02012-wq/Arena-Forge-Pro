"""Compute conservative intra-frame movement; not a full per-paw contact track."""
from pathlib import Path
import json,sys,itertools
src,out=map(Path,sys.argv[1:])
d=json.loads((src/'checks.json').read_text())
assert len(d['runs'])==12
report=[]
for a in d['runs']:
 w,t,l=a['width'],a['team'],a['lane']
 assert (a['rows'][-1]['unit'][0]-a['rows'][0]['unit'][0])*(1 if t=='ally' else -1)>.3,(w,t,l,'wrong signed movement')
 pose=[]
 for i,r in enumerate(a['rows']):
  p=r['paint']
  assert all(x['team']==t for x in p)
  pose.append((i+1,p[-1] if p and p[-1]['state']=='walk' else None))
 holds=[]
 for k,g in itertools.groupby(pose,key=lambda z:(z[1]['frame'],z[1]['direction'],z[1]['extraPose']) if z[1] else None):
  v=list(g)
  if k is None or k[2] or len(v)<2:continue
  xx=[p['x'] for _,p in v];yy=[p['y'] for _,p in v];size=[p['px'] for _,p in v]
  # If a frame is held with unchanged scale and ground y, its attached
  # silhouette points (including a planted paw) translate by this same amount.
  if max(yy)-min(yy)>.25 or max(size)-min(size)>.25:continue
  holds.append(dict(frame=k[0],first=v[0][0],last=v[-1][0],dx=round(max(xx)-min(xx),3)))
 unique=sorted({p['frame'] for _,p in pose if p})
 assert len(unique)==8 and len(holds)>8,(w,t,l,unique,len(holds))
 report.append(dict(width=w,team=t,lane=l,walk_frames=unique,holds=len(holds),top=max(holds,key=lambda x:x['dx'])))
out.write_text(json.dumps(report,indent=2));print('12 direction/lane/width stride traces; ground-paw held-frame movement only, not full gait acceptance')
