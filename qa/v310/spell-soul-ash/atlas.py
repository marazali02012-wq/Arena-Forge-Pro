from pathlib import Path
from PIL import Image
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('raw')
a=Image.new('RGBA',(960,70))
for i in range(10):
 im=Image.open(p/f'{i:02}.png').convert('RGBA')
 x,y,X,Y=im.getbbox()
 assert im.size==(96,70) and 0<x<X<96 and 0<y<Y<70
 a.paste(im,(i*96,0))
a.save(sys.argv[2] if len(sys.argv)>2 else 'soul.webp',lossless=True,method=6)
