"""Combine verified A01 QA atlases, only replacing the walking payload."""
from base64 import b64decode,b64encode
from hashlib import sha256
from pathlib import Path
import re,sys
assert len(sys.argv)==5, 'Usage: source output grounded-webp source-sha256'
source,output,atlas=map(Path,sys.argv[1:4])
expected=sys.argv[4]
raw=source.read_bytes()
assert sha256(raw).hexdigest()==expected and not output.exists()
asset=atlas.read_bytes()
assert sha256(asset).hexdigest()=='9b729c6468594dc33022bc98c488846b4c97ca7d9a2cde078d89f557c8aea361'
pat=rb'"afn_gece_yirticisi/walk":"data:image/webp;base64,([^"]+)"'
m=list(re.finditer(pat,raw))
assert len(m)==1
slot=m[0];assert sha256(b64decode(slot[1],validate=True)).hexdigest()=='a508c9789a1461e5c52cef358173833dbc4d0d28f2ef9bddd628bc664ba198c8'
l,r=slot.span(1);data=b64encode(asset)
out=raw[:l]+data+raw[r:]
ms=list(re.finditer(pat,out));assert len(ms)==1 and ms[0][1]==data
l,r=ms[0].span(1);assert out[:l]+slot[1]+out[r:]==raw
output.write_bytes(out)
print(sha256(out).hexdigest(),'one walk atlas payload replaced; byte-for-byte rollback PASS')
