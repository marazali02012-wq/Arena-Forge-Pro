"""Isolated eight-frame hurt art; the active product HTML is never written."""
from base64 import b64decode,b64encode
from hashlib import sha256
from pathlib import Path
from io import BytesIO
from PIL import Image
import re,sys
src,dst,asset=map(Path,sys.argv[1:])
raw=src.read_bytes();assert sha256(raw).hexdigest()=='ea56d847f4de29b77f3f8e55ae01b194169459b820cd64934ee7f2198ea2ce41' and not dst.exists()
a=asset.read_bytes()
assert sha256(a).hexdigest()=='9f66b7c3583a7adfd1b771fdd1bba2b471e7f641611b2a035e4f575aba25166d'
im=Image.open(BytesIO(a)).convert('RGBA');assert im.size==(640,320)
for y in (0,160):
 for x in (0,160,320,480):
  b=im.crop((x,y,x+160,y+160)).getbbox();assert b and min(b[:2])>0 and max(b[2:])<160,b
p=rb'"afn_gece_yirticisi/hurt":"data:image/webp;base64,([^"]+)"'
m=list(re.finditer(p,raw));assert len(m)==1
s=m[0];assert sha256(b64decode(s[1],validate=True)).hexdigest()=='9eed9622e8884643bdc3e7f4a49fbc2b1208b6b26fc639e040714f533a135851'
l,r=s.span(1);data=b64encode(a);out=raw[:l]+data+raw[r:]
before=b"type==='afn_gece_yirticisi' && (state==='idle'||state==='walk'||state==='attack') && img.naturalWidth===640"
after=b"type==='afn_gece_yirticisi' && (state==='idle'||state==='walk'||state==='attack'||state==='hurt') && img.naturalWidth===640"
assert out.count(before)==1
out=out.replace(before,after)
rev=out.replace(after,before);back=list(re.finditer(p,rev));assert len(back)==1 and back[0][1]==data
l,r=back[0].span(1);assert rev[:l]+s[1]+rev[r:]==raw
dst.write_bytes(out);print(sha256(out).hexdigest(),'exact reverse PASS')
