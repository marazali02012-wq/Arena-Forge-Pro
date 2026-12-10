"""Isolated A01 idle-only comparison. Do not integrate as a complete animation."""
from pathlib import Path
from hashlib import sha256
from base64 import b64decode,b64encode
from io import BytesIO
import re,sys
from PIL import Image

BASE="a7fdae97556be7ac9c592bb3980f68471e61dc9d9b082de16b1eb7a6664c987f"
base,dst,concept=map(Path,sys.argv[1:4])
raw=base.read_bytes()
assert sha256(raw).hexdigest()==BASE and not dst.exists(), 'Wrong baseline or output already exists'
key=rb'("afn_gece_yirticisi/idle":"data:image/webp;base64,)([^"]+)'
hits=list(re.finditer(key,raw))
assert len(hits)==1
hit=hits[0]; original=b64decode(hit[2],validate=True)
assert sha256(original).hexdigest()=="a50822544449496aac4cbceac07951330765548d8a06127fb34837f1eb31f14b"
old=Image.open(BytesIO(original)).convert('RGBA')
assert old.size==(320,160)
art=Image.open(concept).convert('RGBA')
art=art.crop(art.getbbox())
canvas=Image.new('RGBA',(640,320))
for n in range(8):
    x,y=(n%4)*80,(n//4)*80
    left,top,right,bottom=old.crop((x,y,x+80,y+80)).getbbox()
    pose=art.resize(((right-left)*2,(bottom-top)*2),Image.Resampling.LANCZOS)
    canvas.alpha_composite(pose,((x+left)*2,(y+top)*2))
out=BytesIO()
canvas.save(out,format='WEBP',quality=91,method=6,exact=True)
new_atlas=out.getvalue()
assert len(new_atlas)<=160000, f'Atlas budget exceeded: {len(new_atlas)}'
insert=b64encode(new_atlas)
span=hit.span(2)
s=raw[:span[0]]+insert+raw[span[1]:]
changes=[]
def replace(before,after):
    global s
    assert s.count(before)==1,before
    s=s.replace(before,after)
    changes.append((before,after))
a=b"const bm = img.naturalWidth >= 1000 ? hdUse(img, type) : null; /* v3.01 */"
replace(a,a+b"\n   const qaA01IdleCell = type==='afn_gece_yirticisi' && state==='idle' && img.naturalWidth===640 && img.naturalHeight===320 ? 160 : meta.cell;")
a=b"const src=bm||img,sc=bm?img._afBmCell:meta.cell,cut="
replace(a,b"const src=bm||img,sc=bm?img._afBmCell:qaA01IdleCell,cut=")
a=b"else ctx.drawImage(img, col * meta.cell, row * meta.cell, meta.cell, meta.cell,\n     -size * .5, 0, size, size);"
replace(a,b"else ctx.drawImage(img, col * qaA01IdleCell, row * qaA01IdleCell, qaA01IdleCell, qaA01IdleCell,\n     -size * .5, 0, size, size);")
rev=s
for old_line,new_line in reversed(changes):
    assert rev.count(new_line)==1
    rev=rev.replace(new_line,old_line)
m=list(re.finditer(key,rev));assert len(m)==1 and m[0][2]==insert
start,end=m[0].span(2)
assert rev[:start]+hit[2]+rev[end:]==raw
dst.write_bytes(s)
print(f'HTML {sha256(s).hexdigest()} ; idle atlas {len(new_atlas)} bytes ; SHA256 {sha256(new_atlas).hexdigest()} ; byte exact reverse PASS')
