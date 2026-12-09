from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
a,b,out=map(Path,sys.argv[1:])
img=Image.new('RGB',(852,752),'#111827')
d=ImageDraw.Draw(img)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
d.text((14,12),'V317 · Eski hareket paketi, aynı 2D çizimler',fill='#f2f6fd',font=f)
d.text((14,49),'Kareler kontrollü Canvas denetiminden. ÖNCE solda, PAKET sağda.',fill='#d0ddf0',font=small)
entries=[(740,'af37_cuce_savasci','Cüce Savaşçı  /  Çekiç hazırlığı'),(740,'afn_sicrayan_kocbasi','Sıçrayan Koçbaşı  /  Saldırı hazırlığı'),(800,'af37_ates_buyucusu','Ateş Büyücüsü  /  Özel hazırlık'),(800,'af37_alev_muhafizi','Alev Muhafızı  /  Normal saldırı')]
for i,(w,id,title) in enumerate(entries):
 x=(i%2)*424+10;y=(i//2)*328+82
 d.text((x,y),title,fill='#ffffff',font=small)
 for j,folder in enumerate((a,b)):
  frame=Image.open(folder/f'{w}-{id}.jpg')
  center=int(w*(.41 if w==740 else .59))
  part=frame.crop((center-48,61,center+48,181)).resize((196,245),Image.Resampling.LANCZOS)
  img.paste(part,(x+j*206,y+34))
  d.text((x+j*206+6,y+287),['ÖNCE','PAKET'][j],fill=['#cfdae8','#8de8bb'][j],font=small)
img.save(out,'WEBP',quality=83,method=5)
