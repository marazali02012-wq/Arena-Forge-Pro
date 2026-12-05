from pathlib import Path
import json, subprocess
from PIL import Image,ImageDraw,ImageFont
p=Path('.')
styles={'bg':'#121923','accent':'#80ddc0','soft':'#b9c4d6','main':'#ecedf2'}
def txt(a,xy,t,size,role='main',bold=False):
 ImageDraw.Draw(a).text(xy,t,fill=styles[role],font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',size))
def scene(team,variant,j):
 return Image.open(p/variant/'motion'/team/f'{j:04}.png').convert('RGB')
def preview(seq,small=False):
 a=Image.new('RGB',(920,590),styles['bg'])
 txt(a,(24,24),'M02  AĞIR ZIRHLI  /  ÇELİK SİPER',31,bold=True)
 team,j,hit=seq
 txt(a,(24,72),('Mavi taraf' if team=='ally' else 'Kırmızı taraf')+' · Gerçek savaş motoru · Yavaş çekim',20,'soft')
 for i,v in enumerate(['old','new']):
  x=24+i*449
  txt(a,(x,124),'ORİJİNAL' if i==0 else 'FBX ADAYI',22,'soft' if i==0 else 'accent',True)
  im=scene(team,v,j)
  a.paste(im.crop((0,7,190,115)).resize((426,242),Image.Resampling.LANCZOS),(x,166))
 txt(a,(24,440),'Darbeyi karşılamadan önce kalkanı kaldırıyor' if j<hit else 'Kalkan darbesi ve hedefin korunma tepkisi',24,'accent',True)
 txt(a,(24,487),'Kalkan, hasar ve itme kuralları değişmedi.',19,'soft')
 txt(a,(24,524),'Aynı 2D minyon; yeni kalkan ve darbe hareketleri.',17,'soft')
 return a
rows=json.loads((p/'new/results.json').read_text())
office=p/'video';office.mkdir(exist_ok=True)
board=Image.new('RGB',(1080,1100),styles['bg']);txt(board,(25,15),'M02 Çelik Siper · Görsel Karşılaştırma',33,bold=True)
idx=0
for row_i,team in enumerate(['ally','enemy']):
 r=next(j for j in rows if j['label']==f'740-{team}-1')
 hit=next(i for i,x in enumerate(r['trace']) if x['event'] and x['hits'])
 for k in range(max(0,hit-10),min(39,hit+11)):
  preview((team,k,hit)).save(office/f'{idx:04}.jpg',quality=92)
  idx+=1
 for i,(step,label) in enumerate([(hit-6,'Hazırlık'),(hit,'Kalkan Darbesi'),(hit+2,'Hedef Tepkisi')]):
  x=22+i*350;y=79+row_i*490
  txt(board,(x,y),('Mavi' if team=='ally' else 'Kırmızı')+' · '+label,21,bold=True)
  for v,variant in enumerate(['old','new']):
   off=y+33+v*224
   txt(board,(x,off),'Orijinal' if v==0 else 'FBX adayı',18,'accent' if v else 'soft')
   board.paste(scene(team,variant,step).resize((332,203),Image.Resampling.LANCZOS),(x,off+23))
board.save('M02_Gorsel_Denetim.webp',quality=78,method=6)
subprocess.run(['ffmpeg','-y','-v','error','-framerate','10','-i',str(office/'%04d.jpg'),'-vf','fps=24,tpad=start_mode=clone:start_duration=0.4:stop_mode=clone:stop_duration=0.5','-c:v','libx264','-threads','2','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart','M02_Celik_Siper_Once_Sonra.mp4'],check=True)
print('paired frames:',idx)
