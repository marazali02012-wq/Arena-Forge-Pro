"""Normalize eight authored attack poses into the existing A01 visual cell coordinates."""
from PIL import Image
from pathlib import Path
from base64 import b64decode
from io import BytesIO
from hashlib import sha256
import re,json,sys
html,art,dst=map(Path,sys.argv[1:])
raw=html.read_bytes()
m=re.findall(rb'"afn_gece_yirticisi/attack":"data:image/webp;base64,([^"]+)"',raw)
assert len(m)==1
original=b64decode(m[0],validate=True)
assert sha256(original).hexdigest()=="71ff06b14d50a3a1402fc05f89391c82be9c03e1b3c665d86fd3a971607bfd7a"
stock=Image.open(BytesIO(original)).convert('RGBA')
g=json.loads(re.findall(rb'"afn_gece_yirticisi":(\{"cell":80,.*?\})',raw)[0])
full=Image.open(art).convert('RGBA');W,H=full.size
out=Image.new('RGBA',(640,320))
poses=[]
for n in range(8):
    c,r=n%4,n//4
    frame=full.crop((round(c*W/4),round(r*H/2),round((c+1)*W/4),round((r+1)*H/2)))
    frame.putalpha(frame.getchannel('A').point(lambda a:0 if a<18 else a))
    box=frame.getbbox()
    assert box and box[0]>0 and box[1]>0 and box[2]<frame.width and box[3]<frame.height,(n,box)
    poses.append(frame.crop(box))
# Preserve one camera scale. Limit maximum reach against the stock artwork.
max_width=max(x.width for x in poses)
scale=min(140/max_width,85/poses[0].height)
for n,pose in enumerate(poses):
    c,r=n%4,n//4
    prior=stock.crop((c*80,r*80,c*80+80,r*80+80)).getbbox()
    resized=pose.resize(tuple(round(v*scale) for v in pose.size),Image.Resampling.LANCZOS)
    bottom=resized.getchannel('A').point(lambda a:255 if a>=100 else 0).getbbox()[3]-1
    y=round(2*g['attack'][n][1])-bottom
    x=max(round(prior[0]*2)-2,min(round(prior[2]*2)-resized.width,(160-resized.width)//2))
    assert x>=0 and x+resized.width<=160 and y>=0 and y+resized.height<=160,(n,x,y,resized.size)
    out.alpha_composite(resized,(c*160+x,r*160+y))
out.save(dst,format='WEBP',quality=91,method=6,exact=True)
print(sha256(dst.read_bytes()).hexdigest(),dst.stat().st_size,scale)
