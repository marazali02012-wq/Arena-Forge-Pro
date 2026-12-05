from PIL import Image,ImageDraw,ImageFont
out=Image.new('RGB',(980,795),'#141923'); d=ImageDraw.Draw(out)
def txt(pos,s,n=26,c='#e6edf8'):
 d.text(pos,s,fill=c,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n))
txt((24,15),'ARENA FORGE · DURUM GÖSTERGELERİ',30)
txt((24,65),'ÖNCE',22,'#cdd8e7');txt((505,65),'SONRA',22,'#86dfb4')
for i,(n,label) in enumerate([('immune','Bağışıklık · Mor kristal'),('buff','Kor Yemini · Kor işareti'),('grow','Gölgeli Kudret · Yeşil filiz')]):
 y=107+i*221;txt((24,y),label,21)
 for j,v in enumerate(['status-prev','status-next']):
  im=Image.open(f'{v}/{n}-21.png').convert('RGB').crop((277,58,442,160))
  out.paste(im.resize((371,174),Image.Resampling.LANCZOS),(24+j*481,y+28))
out.save('Arena_Durum_Efektleri_Once_Sonra.jpg',quality=89)
