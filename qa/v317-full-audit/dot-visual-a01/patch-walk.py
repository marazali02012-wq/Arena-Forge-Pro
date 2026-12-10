"""Add an isolated A01 locomotion atlas to the exact idle QA candidate."""
from base64 import b64encode,b64decode
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from PIL import Image
import re,sys
assert len(sys.argv) in (4,5) and (len(sys.argv)==4 or sys.argv[4]=='--grounded')
src,dst,asset=map(Path,sys.argv[1:4])
expect='9b729c6468594dc33022bc98c488846b4c97ca7d9a2cde078d89f557c8aea361' if len(sys.argv)==5 else 'a508c9789a1461e5c52cef358173833dbc4d0d28f2ef9bddd628bc664ba198c8'
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='c0e10abd081d6f0bfa7c207926f531500586628f7cc113b9f564b0a4d19095d4' and not dst.exists()
atlas=asset.read_bytes()
assert sha256(atlas).hexdigest()==expect
im=Image.open(BytesIO(atlas)).convert('RGBA')
assert im.size==(640,320)
boxes=[im.crop((x,y,x+160,y+160)).getbbox() for y in (0,160) for x in (0,160,320,480)]
assert all(b and b[0]>0 and b[1]>0 and b[2]<160 and b[3]<160 for b in boxes)
pat=rb'"afn_gece_yirticisi/walk":"data:image/webp;base64,([^"]+)"'
ms=list(re.finditer(pat,raw)); assert len(ms)==1
m=ms[0]; assert sha256(b64decode(m[1],validate=True)).hexdigest()=='a5fbc63c7555c3b0711f56fff22270d43862076c257eeb151db3b144946867df'
l,r=m.span(1)
old=b"type==='afn_gece_yirticisi' && state==='idle' && img.naturalWidth===640"
new=b"type==='afn_gece_yirticisi' && (state==='idle'||state==='walk') && img.naturalWidth===640"
digits=b64encode(atlas)
doc=raw[:l]+digits+raw[r:]
assert doc.count(old)==1
doc=doc.replace(old,new)
undo=doc.replace(new,old)
v=list(re.finditer(pat,undo));assert len(v)==1 and v[0][1]==digits
l,r=v[0].span(1);assert undo[:l]+m[1]+undo[r:]==raw
dst.write_bytes(doc)
print(sha256(doc).hexdigest(), 'exact rollback PASS; cell alpha boxes',boxes)
