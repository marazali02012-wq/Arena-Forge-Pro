"""Visually align A01 walk paw baseline to its existing renderer anchor; no simulation changes."""
from PIL import Image
from pathlib import Path
from hashlib import sha256
import re,json,sys
src,atlas,result=map(Path,sys.argv[1:])
source=src.read_bytes()
raw=atlas.read_bytes()
assert sha256(raw).hexdigest()=='a508c9789a1461e5c52cef358173833dbc4d0d28f2ef9bddd628bc664ba198c8'
rows=re.findall(rb'"afn_gece_yirticisi":(\{"cell":80,.*?\})',source)
assert len(rows)==1
meta=json.loads(rows[0]);assert meta['cell']==80 and meta['cols']==4 and len(meta['walk'])==8
im=Image.open(atlas).convert('RGBA');assert im.size==(640,320)
out=Image.new('RGBA',im.size)
def contact(f): return f.getchannel('A').point(lambda v:255 if v>=100 else 0).getbbox()[3]-1
records=[]
for n,(_,feet,*_) in enumerate(meta['walk']):
    x,y=160*(n%4),160*(n//4)
    frame=im.crop((x,y,x+160,y+160))
    a=contact(frame); delta=round(2*feet)-a
    assert abs(delta)<=4,(n,delta)
    box=frame.getbbox()
    assert box[1]+delta>=0 and box[3]+delta<=160
    out.paste(frame,(x,y+delta))
    moved=out.crop((x,y,x+160,y+160))
    assert contact(moved)==round(2*feet)
    assert frame.crop(box).tobytes()==moved.crop(moved.getbbox()).tobytes()
    records.append([n+1,a,int(feet*2),delta])
assert any(r[3] for r in records)
out.save(result,format='WEBP',lossless=True,exact=True,method=6)
check=Image.open(result).convert('RGBA')
assert check.tobytes()==out.tobytes()
print(json.dumps(dict(frames=records,after_max_atlas_px=0,before_max_atlas_px=max(abs(x[3]) for x in records),sha256=sha256(result.read_bytes()).hexdigest(),bytes=result.stat().st_size),indent=1))
