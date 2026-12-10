from PIL import Image,ImageDraw
from pathlib import Path
import sys
before,after=(Path(x) for x in sys.argv[1:3])
res=Image.new('RGB',(648,446),'#151d2b')
d=ImageDraw.Draw(res)
for row,(width,side) in enumerate(((740,'ally'),(800,'enemy'))):
 name=f'{width}-{side}-0-51.webp'
 for col,(p,label) in enumerate(((before,'ONCE'),(after,'ADAY'))):
  im=Image.open(p/name).convert('RGB');w,h=im.size
  tile=im.crop((int(w*.429),int(h*.145),int(w*.573),int(h*.322))).resize((306,185),Image.Resampling.LANCZOS)
  x=col*324;y=row*223
  d.text((x+9,y+6),f'{width} · {label} | ayni 51. kare',fill='white')
  res.paste(tile,(x+9,y+24))
res.save('G01-KIYAS.webp',quality=87)
