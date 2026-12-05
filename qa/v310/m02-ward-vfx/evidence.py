from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
def text(im,xy,s,n,c='#ecf2fb',b=False):
 ImageDraw.Draw(im).text(xy,s,fill=c,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n))
out=Image.new('RGB',(1170,1070),'#121927')
text(out,(30,23),'ARENA FORGE PRO · ÇELİK SİPER',40,b=True)
text(out,(32,79),'Gerçek kontrollü savaş kareleri · görsel karşılaştırma',24,'#bbc9de')
for j,team in enumerate(['ally','enemy']):
 y=149+j*275
 for i,k in enumerate(['prev','next']):
  x=30+i*567
  text(out,(x,y),('Mavi' if team=='ally' else 'Kırmızı')+' · '+('Eski beyazımsı çember' if i==0 else 'Yeni çelik plakalar'),26,'#8ddcb8' if i else '#dce6f6',True)
  im=Image.open(Path(k,f'{team}-34.png')).convert('RGB')
  crop=im.crop((282,66,459,147)).resize((526,241),Image.Resampling.LANCZOS)
  out.paste(crop,(x,y+30))
y=712
text(out,(31,y),'Diğer durum göstergeleri (kontrollü örnek)',30,b=True)
im=Image.open('prev/other-statuses.png').convert('RGB').crop((266,99,480,212))
out.paste(im.resize((537,285),Image.Resampling.LANCZOS),(30,765))
text(out,(589,778),'• Bağışıklık: gövdeyi örten açık oval',21)
text(out,(589,837),'• Kalkan dışı durumlar: aynı şekil,',21)
text(out,(608,868),'  farklı renk',21)
text(out,(589,930),'• Turuncu vuruş patlaması ayrı efekt;',21)
text(out,(608,961),'  henüz değiştirilmedi.',21)
out.save('Arena_Celik_Siper_Efekt_Denetimi.webp',quality=83,method=6)
out.save('Arena_Celik_Siper_Efekt_Denetimi.jpg',quality=89)
