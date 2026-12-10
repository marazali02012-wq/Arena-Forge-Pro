from PIL import Image
from pathlib import Path
import sys,hashlib
s=Image.open(sys.argv[1]).convert('RGBA');w,h=s.size
dst=Image.new('RGBA',(640,320))
# A01 old walking cycle anchor (80px exact source; computed separately).
for n in range(8):
 c,r=n%4,n//4
 f=s.crop((round(c*w/4),round(r*h/2),round((c+1)*w/4),round((r+1)*h/2)))
 f.putalpha(f.getchannel('A').point(lambda v:0 if v<18 else v))
 box=f.getbbox();assert box and box[0]>0 and box[1]>0 and box[2]<f.width and box[3]<f.height,(n,box)
 # Use one camera scale across the entire cycle. Preserve actual head/limb motion.
 scale=.31
 anchor=round(f.height*.77);mid=round(f.width/2)
 crop=f.crop(box);crop=crop.resize(tuple(round(x*scale) for x in crop.size),Image.Resampling.LANCZOS)
 x=80+round((box[0]-mid)*scale); y=122+round((box[1]-anchor)*scale)
 assert 0<=x and x+crop.width<=160 and 0<=y and y+crop.height<=160,(n,x,y,crop.size)
 dst.alpha_composite(crop,(c*160+x,r*160+y))
dst.save('walk-atlas.webp',quality=91,method=6,exact=True)
with open('walk-atlas.webp','rb') as f:
 b=f.read();print(len(b),hashlib.sha256(b).hexdigest())
