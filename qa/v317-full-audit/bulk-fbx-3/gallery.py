from PIL import Image,ImageDraw
import sys,json
from pathlib import Path
before,after,out=map(Path,sys.argv[1:4])
j=json.loads((after/'checks.json').read_text())
keys=('special-0.25','special-0.52','special-0.83','cast-0.25','cast-0.52','cast-0.83')
img=Image.new('RGB',(856,705),'#08131a')
d=ImageDraw.Draw(img)
d.text((16,7),'Arsiv ekipmani | Ust satir: once, alt satir: sonra | Hazirlik > uygulama',fill='#ffe9ac')
for bi,r in enumerate(j['runs']):
 for ri,(id,data) in enumerate(r['visual'].items()):
  y=(bi*2+ri)*168+26
  d.text((16,y),f"{r['w']}x360 | {id.removeprefix('afn_')}",fill='#def8f9')
  x0,yy=round(data[0]['x']),round(data[0]['y'])
  for row,root in enumerate((before,after)):
   d.text((16,y+26+row*67),'Once' if not row else 'Sonra',fill='#ffe9ac')
   for col,k in enumerate(keys):
    v=Image.open(root/f"{r['w']}-{id}-{k}.png").convert('RGB')
    v=v.crop((x0-62,yy-74,x0+62,yy+6)).resize((118,76),Image.Resampling.LANCZOS)
    img.paste(v,(110+col*121,y+15+row*73))
img.save(out,quality=82)
