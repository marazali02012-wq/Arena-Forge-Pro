"""Isolated eight-frame strike art; the active product HTML is never written."""
from base64 import b64decode,b64encode
from hashlib import sha256
from pathlib import Path
from io import BytesIO
from PIL import Image
import re,sys
src,dst,asset=map(Path,sys.argv[1:])
raw=src.read_bytes();assert sha256(raw).hexdigest()=='ca384522330aff66b44e74b965ec28925d77dc82b61f1b88e7354ce2854f4fb6' and not dst.exists()
a=asset.read_bytes()
assert sha256(a).hexdigest()=='df5318248cbc10461b65972520beae45bd9e44719f9ac05bbe2ae18c5930b01a'
im=Image.open(BytesIO(a)).convert('RGBA');assert im.size==(640,320)
for y in (0,160):
 for x in (0,160,320,480):
  b=im.crop((x,y,x+160,y+160)).getbbox();assert b and min(b[:2])>0 and max(b[2:])<160,b
p=rb'"afn_gece_yirticisi/attack":"data:image/webp;base64,([^"]+)"'
m=list(re.finditer(p,raw));assert len(m)==1
s=m[0];assert sha256(b64decode(s[1],validate=True)).hexdigest()=='71ff06b14d50a3a1402fc05f89391c82be9c03e1b3c665d86fd3a971607bfd7a'
l,r=s.span(1);data=b64encode(a);out=raw[:l]+data+raw[r:]
before=b"type==='afn_gece_yirticisi' && (state==='idle'||state==='walk') && img.naturalWidth===640"
after=b"type==='afn_gece_yirticisi' && (state==='idle'||state==='walk'||state==='attack') && img.naturalWidth===640"
assert out.count(before)==1
out=out.replace(before,after)
rev=out.replace(after,before);back=list(re.finditer(p,rev));assert len(back)==1 and back[0][1]==data
l,r=back[0].span(1);assert rev[:l]+s[1]+rev[r:]==raw
dst.write_bytes(out);print(sha256(out).hexdigest(),'exact reverse PASS')
