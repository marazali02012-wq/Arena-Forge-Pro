from PIL import Image
from pathlib import Path
import json, sys
root=Path(sys.argv[1])
im=Image.open(root/'buz-elementali-konsept.webp').convert('RGBA')
assert im.size==(190,338)
# Keep more lateral mass at battle scale while preserving the concept's main silhouette.
size=(142,212); offset=(57,20)
out=Image.new('RGBA',(512,256))
out.paste(im.resize(size,Image.Resampling.LANCZOS),offset)
out.save(root/'ice-atlas.webp',quality=93,method=6)
def pt(p):return [round(offset[i]+p[i]*size[i]/im.size[i],2) for i in (0,1)]
keys={'hd':(107,76),'nk':(106,108),'pv':(103,166),'sL':(52,100),'eL':(43,147),'hL':(28,205),'sR':(150,101),'eR':(157,151),'hR':(171,208),'iL':(80,178),'kL':(64,243),'fL':(40,321),'iR':(117,178),'kR':(126,248),'fR':(143,318)}
rig={k:pt(p) for k,p in keys.items()}
rig.update(f=1,atk='punch',wh='R',body='heavy',hr=18,ar=15,lr=14,w=[],fist=1.33,tone=[1,1],**{'hat':pt((82,40))+pt((120,86))})
(root/'ice-rig.json').write_text(json.dumps(rig,separators=(',',':'))+'\n')
