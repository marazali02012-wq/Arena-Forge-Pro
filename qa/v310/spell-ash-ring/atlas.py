from pathlib import Path
from PIL import Image
import sys
src,out=sys.argv[1:]
im=Image.new('RGBA',(8*210,103))
for i in range(8):
 p=Image.open(Path(src)/f'{i:02}.png').convert('RGBA')
 assert p.size==(210,103) and p.getbbox()
 im.paste(p,(i*210,0))
im.save(out,'WEBP',method=6,quality=85,exact=True)
