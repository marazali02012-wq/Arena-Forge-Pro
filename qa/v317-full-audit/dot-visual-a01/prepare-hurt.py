"""Fit eight original recoil poses without changing engine coordinates or attack timing."""
from PIL import Image
from pathlib import Path
from base64 import b64decode
from io import BytesIO
from hashlib import sha256
import re,json,sys
html,art,dst=map(Path,sys.argv[1:])
raw=html.read_bytes()
m=re.findall(rb'"afn_gece_yirticisi/hurt":"data:image/webp;base64,([^"]+)"',raw)
assert len(m)==1
original=b64decode(m[0],validate=True)
assert sha256(original).hexdigest()=="9eed9622e8884643bdc3e7f4a49fbc2b1208b6b26fc639e040714f533a135851"
g=json.loads(re.findall(rb'"afn_gece_yirticisi":(\{"cell":80,.*?\})',raw)[0])
full=Image.open(art).convert('RGBA');W,H=full.size
out=Image.new('RGBA',(640,320))
poses=[]
for n in range(8):
 c,r=n%4,n//4
 f=full.crop((round(c*W/4),round(r*H/2),round((c+1)*W/4),round((r+1)*H/2)))
 f.putalpha(f.getchannel('A').point(lambda a:0 if a<22 else a))
 box=f.getbbox()
 assert box and box[0]>0 and box[1]>0 and box[2]<f.width and box[3]<f.height,(n,box)
 poses.append(f.crop(box))
scale=min(124/max(f.width for f in poses),86/poses[0].height)
for n,f in enumerate(poses):
 c,r=n%4,n//4
 f=f.resize(tuple(round(q*scale) for q in f.size),Image.Resampling.LANCZOS)
 f.putalpha(f.getchannel('A').point(lambda a:0 if a<20 else a))
 feet=f.getchannel('A').point(lambda a:255 if a>=100 else 0).getbbox()[3]-1
 y=round(2*g['hurt'][n][1])-feet
 x=(160-f.width)//2
 assert 0<=x and 0<=y and x+f.width<=160 and y+f.height<=160,(n,x,y)
 out.alpha_composite(f,(c*160+x,r*160+y))
out.save(dst,format='WEBP',quality=91,method=6,exact=True)
print(sha256(dst.read_bytes()).hexdigest(),dst.stat().st_size)
