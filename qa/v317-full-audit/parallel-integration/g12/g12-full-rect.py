"""G12 candidate: test real full pill/caption rectangles, exact V320 only."""
from hashlib import sha256
from pathlib import Path
import sys
src,dst=map(Path,sys.argv[1:])
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777'
pairs=[
(b'  for(const yy of ys){const py=cy(yy);if(Math.abs(py-y)>Math.max(35,size*3))continue;',
 b'''  // Cache measured HUD pills even if the candidate moves below the legacy band.
  if(!af310AbilityPillRects)af310AvoidArenaPills(x,Math.min(y,H*.31),half,size,team);
  const pills=af310AbilityPillRects||[];
  const pillYs=pills.map(p=>p.b+size+6);
  for(const yy of ys.concat(pillYs)){
    const py=cy(yy),ordinary=Math.max(35,size*3);
    if(Math.abs(py-y)>ordinary&&!(pillYs.includes(yy)&&Math.abs(py-y)<=Math.max(ordinary,H*.16)))continue;'''),
(b'      if(af310AvoidArenaPills(px,py,half,size,team)!==px)continue;',
 b'''      if(af310AvoidArenaPills(px,py,half,size,team)!==px)continue;
      if(pills.some(p=>p.l<r.r+4&&p.r>r.l-4&&p.t<r.b+2&&p.b>r.t-2))continue;''')
]
out=raw
for a,b in pairs:
 assert out.count(a)==1
 out=out.replace(a,b,1)
back=out
for a,b in reversed(pairs):
 assert back.count(b)==1
 back=back.replace(b,a,1)
assert back==raw
with dst.open('xb') as f:f.write(out)
print(sha256(out).hexdigest())
