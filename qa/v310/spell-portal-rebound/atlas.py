from PIL import Image
from pathlib import Path
import sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path('raw')
a=Image.new('RGBA',(960,80))
for i in range(10):
 im=Image.open(p/f'{i:02}.png').convert('RGBA')
 assert im.size==(96,80)
 l,t,r,b=im.getbbox();assert 0<l<r<96 and 0<t<b<80
 a.paste(im,(i*96,0))
a.save(sys.argv[2] if len(sys.argv)>2 else 'wave.webp',lossless=True,method=6)
