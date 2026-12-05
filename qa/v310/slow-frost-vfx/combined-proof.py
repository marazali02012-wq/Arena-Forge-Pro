from PIL import Image,ImageDraw,ImageFont
A=Image.new('RGB',(1040,965),'#111a26');d=ImageDraw.Draw(A)
def txt(x,y,s,n=26,c='#e9f1fc'):
 d.text((x,y),s,fill=c,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n))
txt(27,16,'ARENA FORGE · EFEKT TEMİZLİĞİ',32)
for r,(label,before,after,box) in enumerate([
('M02 · Yüksek altın patlamanın yerine alçak çelik darbe','prev/ally-25.png','next/ally-25.png',(290,74,465,152)),
('Buz Çatlağı · Yavaşlatma çemberinin yerine buz kristali','slow-prev3/ally-24.png','slow-next3/ally-24.png',(436,59,550,161))]):
 y=80+r*420;txt(27,y,label,23)
 for j,f in enumerate((before,after)):
  x=29+j*515;txt(x,y+51,'Önce' if j==0 else 'Sonra',23,'#afcabd' if j==0 else '#88dfc0')
  img=Image.open(f).convert('RGB').crop(box); img.thumbnail((112,112)); img=Image.open(f).convert('RGB').crop(box)
  w,h=img.size;factor=min(476/w,290/h);img=img.resize((int(w*factor),int(h*factor)),Image.Resampling.LANCZOS)
  A.paste(img,(x,y+82))
txt(23,920,'Gerçek oyun kareleri. Hasar ve süre kuralları değişmedi.',19,'#b5c5d9')
A.save('Arena_Efekt_Temizligi_Once_Sonra.jpg',quality=88)
