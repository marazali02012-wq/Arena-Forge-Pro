#!/usr/bin/env python3
"""Split existing dwarf pixels into pre-existing AF321 body/weapon halves."""
import base64,io,re,sys
from PIL import Image,ImageChops,ImageDraw,ImageOps
from pathlib import Path
s=Path(sys.argv[1]).read_bytes()
m=re.search(rb'"unit\.atlas\.af37_cuce_savasci":"data:image/webp;base64,([^"]+)',s)
a=Image.open(io.BytesIO(base64.b64decode(m[1]))).convert('RGBA')
assert a.size==(512,256) and a.crop((256,0,512,256)).getbbox() is None
assert a.crop((0,0,256,256)).getbbox()
body=a.crop((0,0,256,256))
def mask(poly):
 x=Image.new('L',(1024,1024));ImageDraw.Draw(x).polygon([(4*u,4*v) for u,v in poly],fill=255)
 return x.resize((256,256),Image.Resampling.LANCZOS)
# Isolate the original metal head and the short visible neck; exclude beard and glove.
cut=mask([(66,166),(73,154),(89,149),(108,151),(119,156),(121,161),(118,178),(116,193),(113,203),(105,208),(96,211),(83,212),(72,207),(66,202),(66,190),(69,182)])
weapon=body.copy()
weapon.putalpha(ImageChops.multiply(body.getchannel('A'),cut))
body.putalpha(ImageChops.multiply(body.getchannel('A'),ImageOps.invert(cut)))
# Recover the rear boot under the removed head with a small copy of its exposed lower pixels.
under=Image.new('RGBA',(256,256))
patch=ImageOps.mirror(a.crop((155,165,206,220))).resize((39,59),Image.Resampling.LANCZOS)
under.paste(patch,(83,159))
under.putalpha(ImageChops.multiply(under.getchannel('A'),mask([(111,162),(127,168),(125,179),(119,188),(116,202),(106,218),(86,220),(89,200),(91,184)])))
under.alpha_composite(body)
out=Image.new('RGBA',(512,256));out.paste(under,(0,0));out.paste(weapon,(256,0))
out.save(sys.argv[2],format='WEBP',lossless=True,method=6)
