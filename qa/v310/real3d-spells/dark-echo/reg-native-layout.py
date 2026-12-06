import json,sys
from pathlib import Path
a,b=[json.loads(Path(p).read_text()) for p in sys.argv[1:]]
for z in (a,b):
 pts=[]
 for r in z['rows']:
  for t in r['trace']:
   for p in t['mesh']:
    # Absolute location is float32 from GL; native anchor uses JS math.
    assert len(p) in (7,8,10) and abs(p[2]-p[-1])<.0001,p
    pts.append((p[2],p[-1]))
    p[2]=0
    p.pop()
 assert pts
 print(len(pts),pts[0],pts[-1])
assert a==b
print('EXACT '+Path(sys.argv[1]).parent.name.split('-layout')[0].replace('adapt-','')+' '+a['rows'][0]['key']+' (native-lane-relative)')
