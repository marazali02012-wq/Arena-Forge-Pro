from PIL import Image
from pathlib import Path
import sys
p=Path(sys.argv[1])
atlas=Image.new('RGBA',(800,52))
for i in range(10):
 a=Image.open(p/f'{i:02}.png').convert('RGBA')
 assert a.size==(80,52) and a.getbbox()
 atlas.paste(a,(80*i,0))
atlas.save(sys.argv[2],lossless=True,method=6)
