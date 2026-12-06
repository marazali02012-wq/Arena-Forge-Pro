from pathlib import Path
from PIL import Image
import sys
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path('raw')
im=Image.new('RGBA',(960,76))
for f in range(10):
 tile=Image.open(src/f'{f:02}.png').convert('RGBA')
 x,y,r,b=tile.getbbox();assert tile.size==(96,76) and 0<x<r<96 and 0<y<b<76
 im.paste(tile,(f*96,0))
im.save(sys.argv[2] if len(sys.argv)>2 else 'meteor.webp',lossless=True,method=6)
