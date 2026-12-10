from PIL import Image,ImageDraw,ImageFont
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
cases=[('normal',11,'Hazirlik / t011'),('normal',12,'Temas / t012'),('normalMiss',12,'Hedef cikti / t012'),('specialMiss',35,'Iptal: yalniz pati / t035'),('special',59,'Gercek cene / t059'),('special',80,'Gercek hasar / t080'),('noTarget',60,'Hedefsiz / t060')]
for width,team in ((740,'ally'),(800,'enemy')):
 out=Image.new('RGB',(680,7*119),'#172330');d=ImageDraw.Draw(out)
 for row,(case,t,l) in enumerate(cases):
  y=row*119
  d.text((4,y),f'STOK | {l}',font=font,fill='white');d.text((344,y),f'YENI | {l}',font=font,fill='white')
  for col,build in enumerate(('seven','combined')):
   src=Image.open(f'{build}/{width}-{team}-L1-{case}-t{t:03d}.webp')
   out.paste(src.resize((330,97)),(col*340,y+20))
 out.save(f'A01-temas-{width}-{team}.webp',quality=89)
