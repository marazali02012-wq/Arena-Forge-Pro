from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
for low,key,visual,frames in [(0,'ally-1-4-740-plain','NORMAL.webp',[(6,'Hazırlık'),(12,'Eski güçlü patlama'),(62,'Giriş ve sürekli alan'),(157,'Son etkin kare'),(158,'Kapanış')]),(1,'ally-1-4-800-dual','LOW.webp',[(62,'İki alan aktif'),(158,'İlki bitti; ikincisi aktif'),(234,'İki alan da bitti')])]:
 out=Image.new('RGB',(920,244*len(frames)),'#181520');d=ImageDraw.Draw(out)
 for j,(k,title) in enumerate(frames):
  for i,label in enumerate(('old','new')):
   p=Path(f'{label}-{low}/{key}-{k}.png')
   q=Image.open(p).convert('RGB')
   q.thumbnail((448,216),Image.Resampling.LANCZOS)
   x=i*460+6;y=j*244
   d.text((x,y+4),f'{"Önce" if i==0 else "Sonra"} · {title} ({.04*(k+1):.2f} sn)',font=f,fill='#fff3d8')
   out.paste(q,(x,y+28))
 out.save(visual,'WEBP',quality=81,method=6)
