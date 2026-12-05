import json, math
from pathlib import Path
here=Path(__file__).parent
src=json.loads((here/'ual-samples.json').read_text())
assert src['sha256']=='d26d0e9f4a202d473194c056045143095a605a53ba1d823ef24055be4b86851d'
r=src['actions']['Sword_Block']
assert (r['first'],r['last'])==(1,38)
clip=r['frames']
def channels(a):
 h,p=a['Head'],a['pelvis']
 return (math.atan2(h[1]-p[1],h[2]-p[2]), h[2], a['hand_l'][2]-p[2])
origin=channels(clip[0]);out=[]
for a in clip:
 q=[x-y for x,y in zip(channels(a),origin)]
 out.append([round(min(.142,max(-.015,q[0]*.60)),4),
             round(min(.125,max(-.025,-q[1]*.335)),4),
             round(min(1,max(0,q[2]/.317)),4)])
(here/'keys.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
