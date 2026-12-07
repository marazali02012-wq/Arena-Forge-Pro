from PIL import Image,ImageDraw
from pathlib import Path
files=[Path(f'perf-outline-still-{i}.png') for i in (0,1)]
a,b=[Image.open(f).convert('RGB').resize((740,360)) for f in files]
out=Image.new('RGB',(740,776),'#101928')
out.paste(a,(0,24));out.paste(b,(0,412))
d=ImageDraw.Draw(out)
d.text((14,7),'ONCE | Takim cizgisi her karede yeniden ciziliyor',fill='white')
d.text((14,393),'SONRA | Takim cizgisi onbellekten geliyor',fill='white')
out.save('outline-visual.webp',quality=80)
out.resize((592,621)).save('outline-review.jpg',quality=85)
