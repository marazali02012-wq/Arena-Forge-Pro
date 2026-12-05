from pathlib import Path
import subprocess
from PIL import Image,ImageDraw,ImageFont
R=Path('foot-video');R.mkdir(exist_ok=True)
def txt(a,p,s,n,c='#e9eff8',bold=False):
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',n)
 ImageDraw.Draw(a).text(p,s,font=font,fill=c)
def panel(mode,i):
 a=Image.new('RGB',(920,550),'#131a25')
 walk=mode=='walk'
 txt(a,(24,20),'M02  AĞIR ZIRHLI  /  AYAK TEMASI',33,bold=True)
 txt(a,(26,70),('Normal yürüyüş · İlk adımlar' if walk else 'Çelik Siper · Kalkanı kaldırma ve vurma')+' · Yavaş çekim',19,'#bcc7db')
 box=(0,3,160,100) if walk else (130,2,275,101)
 for k,d in enumerate(('rec-old','rec-new')):
  x=25+k*448
  txt(a,(x,131),'ÖNCE' if k==0 else 'SONRA',23,'#c8d2df' if k==0 else '#82e3be',True)
  img=Image.open(Path(d)/mode/f'{i:03}.png').convert('RGB').crop(box)
  a.paste(img.resize((425,267),Image.Resampling.LANCZOS),(x,165))
 txt(a,(26,465),'İlk adımda basılı ayak sabit kalıyor.' if walk else 'Asker yerinde basıyor; rakibin gerçek itişi korunuyor.',22,'#82e3be',True)
 return a
n=0
for mode,idx in [('normal',range(0,30)),('walk',range(0,28))]:
 for i in idx:
  panel(mode,i).save(R/f'{n:04}.jpg',quality=91);n+=1
subprocess.run(['ffmpeg','-y','-v','error','-framerate','12','-i',str(R/'%04d.jpg'),'-vf','fps=24,tpad=start_mode=clone:start_duration=0.35:stop_mode=clone:stop_duration=0.5','-threads','2','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart','M02_Ayak_Kaymasi_Once_Sonra.mp4'],check=True)
print(n,'paired game frames')
