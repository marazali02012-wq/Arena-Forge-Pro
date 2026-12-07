from PIL import Image
from pathlib import Path
import json, sys
src, root = Path(sys.argv[1]), Path(sys.argv[2])
im=Image.open(src).convert('RGBA')
assert im.size==(1199,1312)
# Discard faint edge speckling, retain a smooth high-coverage antialias.
im.putalpha(im.getchannel('A').point(lambda a: 0 if a<31 else round((a-31)*255/224)))
bounds=(60,10,1104,1300)
im=im.crop(bounds)
preview=im.resize((274,339), Image.Resampling.LANCZOS)
preview.save(root/'tas-devi-konsept.webp',quality=90,method=6)
size=(174,215); offset=(41,19)
atlas=Image.new('RGBA',(512,256))
atlas.paste(im.resize(size,Image.Resampling.LANCZOS),offset)
atlas.save(root/'stone-atlas.webp',quality=91,method=6)
def pt(p):return [round(offset[i]+(p[i]-bounds[i])*size[i]/(bounds[i+2]-bounds[i]),2) for i in (0,1)]
points={
 'hd':(667,184),'nk':(661,325),'pv':(647,690),'sL':(361,299),'eL':(223,491),'hL':(229,708),
 'sR':(841,319),'eR':(950,487),'hR':(991,679),'iL':(498,762),'kL':(452,972),'fL':(393,1212),
 'iR':(766,753),'kR':(823,914),'fR':(827,1114)}
r={k:pt(p) for k,p in points.items()}
r.update(f=1,atk='punch',wh='R',body='heavy',hr=28,ar=17,lr=17,w=[],fist=1.6,tone=[1,1])
(root/'stone-rig.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
