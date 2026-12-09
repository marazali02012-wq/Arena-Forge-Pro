from pathlib import Path
from PIL import Image,ImageDraw,ImageChops
import sys,json
a,b,dst=map(Path,sys.argv[1:4]);z=json.loads((b/'checks.json').read_text())
board=Image.new('RGB',(960,1428),'#101921');d=ImageDraw.Draw(board)
for k,r in enumerate(z['runs']):
 w=r['w']; yy=k*710
 d.text((10,yy+6),f'{w}x360 | Solda once / sagda sonra | Ayni motor adimi',fill='#ffe1a3')
 for n,(unit,rows) in enumerate(r['real'].items()):
  available=[]
  for p in b.glob(f'{w}-{unit}-*.webp'):
   i=int(p.stem.rsplit('-',1)[1]);q=a/p.name
   if not q.exists() or not rows[i]['paint']:continue
   B=Image.open(p).convert('RGB');A=Image.open(q).convert('RGB')
   # Locate the strongest changed region inside the actual battle, not a fixed team-side crop.
   from PIL import ImageFilter
   D=ImageChops.difference(A,B).convert('L')
   grid=D.crop((4,94,w-4,250)).resize((max(1,w//12),13),Image.Resampling.BOX).filter(ImageFilter.BoxBlur(1))
   values=list(grid.getdata());idx=max(range(len(values)),key=values.__getitem__)
   cx=4+round((idx%grid.width+.5)*(w-8)/grid.width);cy=94+12*(idx//grid.width)+6
   x0=max(0,min(w-190,cx-95));y0=max(70,min(152,cy-52))
   crop=(x0,y0,x0+190,y0+132)
   AA,BB=A.crop(crop),B.crop(crop)
   diff=max(values)
   available.append((diff,i,AA,BB))
  if not available:continue
  _,i,A,B=max(available,key=lambda item:item[0])
  x=(n%3)*320;y=yy+30+(n//3)*225
  d.text((x+5,y),f"{unit[4:]}  /  adim {i}",fill='#e6f9ff')
  for off,im in ((5,A),(163,B)):
   canvas=im.resize((152,115),Image.Resampling.LANCZOS)
   board.paste(canvas,(x+off,y+16))
   c=im.crop((22,31,168,113)).resize((152,85),Image.Resampling.LANCZOS)
   board.paste(c,(x+off,y+133))
board.save(dst,quality=80)
