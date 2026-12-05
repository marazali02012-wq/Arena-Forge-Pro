from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
out=Image.new('RGB',(1000,655),'#121a25');d=ImageDraw.Draw(out)
def t(x,y,s,n=21,c='#e6edf5'):
 d.text((x,y),s,fill=c,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n))
t(24,15,'ARENA FORGE · ORTAK KALKAN ÇEMBERİ',31)
for i,(mode,phase,label) in enumerate([('generic',21,'Gök Zırhı · çember yerine küçük zırh işareti'),('m02',27,'Çelik Siper · M02’nin mavi plakası korunuyor')]):
 y=79+i*272
 t(24,y,label,23)
 for j,p in enumerate(('whole-prev','whole-next')):
  x=24+j*490;t(x,y+39,'Önce' if j==0 else 'Sonra',20,'#aec2dc' if j==0 else '#8be3bb')
  im=Image.open(Path(p,f'{mode}-{phase}.png')).convert('RGB').crop((286,66,454,147)).resize((432,208),Image.Resampling.LANCZOS)
  out.paste(im,(x,y+63))
out.save('Ortak_Kalkan_Once_Sonra.jpg',quality=89)
out.save('shared-ward-proof.webp',quality=80,method=6)
