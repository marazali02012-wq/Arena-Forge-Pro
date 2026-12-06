from pathlib import Path
from PIL import Image
out=Image.new('RGBA',(768,80))
paths=sorted(Path('frames').glob('*.png'));assert len(paths)==8
for i,p in enumerate(paths):
 im=Image.open(p).convert('RGBA').resize((96,80),Image.Resampling.LANCZOS);assert im.getbbox();out.paste(im,(i*96,0))
out.save('splash.webp',quality=90,method=6)
