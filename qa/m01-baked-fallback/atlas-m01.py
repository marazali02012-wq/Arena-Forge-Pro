from pathlib import Path
from PIL import Image
import json,sys
root=Path(sys.argv[1]); dest=Path(sys.argv[2])
m=json.loads((root/'meta.json').read_text())
ims=[Image.open(root/f'mesh-{i:02}.png').convert('RGBA') for i in range(1,17)]
boxes=[im.getbbox() for im in ims]
assert all(boxes)
l,t,r,b=[min(x[0] for x in boxes)-2,min(x[1] for x in boxes)-2,max(x[2] for x in boxes)+2,max(x[3] for x in boxes)+2]
w,h=r-l,b-t
res=Image.new('RGBA',(4*w,4*h))
for i,im in enumerate(ims):res.paste(im.crop((l,t,r,b)),(i%4*w,i//4*h))
res.save(dest,lossless=True,method=6)
m.update({'crop':[l,t,w,h]})
dest.with_suffix('.json').write_text(json.dumps(m,indent=2))
