from pathlib import Path
from PIL import Image
out=Image.new('RGBA',(768,80))
for i,p in enumerate(sorted(Path('frames').glob('*.png'))):
 assert i<8
 im=Image.open(p).convert('RGBA').resize((96,80),Image.Resampling.LANCZOS)
 assert im.getbbox();out.paste(im,(96*i,0))
assert i==7
out.save('vow.webp',lossless=False,quality=91,method=6)
