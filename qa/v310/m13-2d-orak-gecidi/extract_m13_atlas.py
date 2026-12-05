#!/usr/bin/env python3
"""Re-layer the original right-hand axe; preserve the offhand and character art."""
from pathlib import Path
import base64,io,re,sys
from PIL import Image,ImageDraw,ImageChops,ImageOps
data=Path(sys.argv[1]).read_bytes()
src=re.search(rb'"unit\.atlas\.af37_elit_kadin_savasci":"data:image/webp;base64,([^"]+)',data)
im=Image.open(io.BytesIO(base64.b64decode(src[1]))).convert('RGBA')
assert im.size==(512,256) and im.crop((256,0,512,256)).getbbox() is None
body=im.crop((0,0,256,256));held=body.copy()
mask4=Image.new('L',(1024,1024))
ImageDraw.Draw(mask4).polygon([(x*4,y*4) for x,y in [(171,142),(179,135),(187,125),(198,118),(219,106),(227,126),(231,145),(225,165),(208,176),(191,176),(184,170),(199,152),(184,143),(174,152)]],fill=255)
mask=mask4.resize((256,256),Image.Resampling.LANCZOS)
held.putalpha(ImageChops.multiply(held.getchannel('A'),mask))
body.putalpha(ImageChops.multiply(body.getchannel('A'),ImageOps.invert(mask)))
canvas=Image.new('RGBA',(512,256));canvas.paste(body,(0,0));canvas.paste(held,(256,0));canvas.save(sys.argv[2],format='WEBP',lossless=True,method=6)
