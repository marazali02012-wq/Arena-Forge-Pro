from pathlib import Path
from hashlib import sha256
import sys
p,q=map(Path,sys.argv[1:]); raw=p.read_bytes()
assert sha256(raw).hexdigest()=='1fea08d0760f60f6d0e26c0819826e6c5727ada55b0a99d67a83dba25b226b9a'
anchor=b"""  else { dx = -w / 2; dy = at.y - px * .55 - h / 2; }
  ctx.save(); ctx.translate(at.x, 0);"""
# Keep the existing world position, hit tick, raster and phase. Reserve the
# target's face/HP space by anchoring this specific overlay lower and smaller.
replacement=b"""  else if (f.card==='af37_kizil_duellocu' && e.s===7 && e.an==='center') {
    w=px*.79; h=w; dx=-w/2; dy=at.y-px*.45;
  }
  else { dx = -w / 2; dy = at.y - px * .55 - h / 2; }
  ctx.save(); ctx.translate(at.x, 0);"""
assert raw.count(anchor)==1
s=raw.replace(anchor,replacement,1)
assert s.replace(replacement,anchor,1)==raw
q.write_bytes(s)
print(sha256(s).hexdigest())
