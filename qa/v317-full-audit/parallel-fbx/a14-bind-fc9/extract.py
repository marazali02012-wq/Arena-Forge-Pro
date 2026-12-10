import hashlib,re,base64,io,sys,json
from pathlib import Path
from PIL import Image
from collections import Counter
src,dir=map(Path,sys.argv[1:3]); data=src.read_bytes()
assert hashlib.sha256(data).hexdigest()=='fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb'
samples=re.findall(rb'"unit\.atlas\.af37_iskelet_kalkanli":"data:image/webp;base64,([^"]+)"',data)
assert len(samples)==1
blob=base64.b64decode(samples[0]);im=Image.open(io.BytesIO(blob)).convert('RGBA')
assert im.size==(512,256)
alpha=im.getchannel('A')
halves=[alpha.crop((x,0,x+256,256)) for x in (0,256)]
counts=[Counter(half.getdata()) for half in halves]
assert len(counts[1])==1 and counts[1][0]==65536
(dir/'atlas.rgba').write_bytes(im.tobytes())
print(json.dumps({'engine':hashlib.sha256(data).hexdigest(),'atlas':hashlib.sha256(blob).hexdigest(),'size':im.size,
  'halves_alpha_gt2':[sum(v for k,v in c.items() if k>2) for c in counts],
  'halves_alpha_nonzero':[65536-c.get(0,0) for c in counts],
  'halves_bbox':[half.getbbox() for half in halves]},indent=2))
