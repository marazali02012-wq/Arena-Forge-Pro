from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,subprocess
A=Path('m01-before-v2');B=Path('m01-after')
data=json.loads((A/'results.json').read_text())['base']
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
small=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def which(team):return next(r for r in data if r['label']==f'base-740-{team}-1')
def frame(d,variant,t,i):
 return Image.open(d/'motion'/variant/t/f'{i:04}.jpg').convert('RGB').resize((740,360),Image.Resampling.LANCZOS)
def compose(team,i,close=False):
 o=Image.new('RGB',(1000,334),'#131927');d=ImageDraw.Draw(o)
 for k,(place,n,title) in enumerate([(A,'base','Önce'),(B,'candidate','Düzeltme')]):
  m=frame(place,n,team,i)
  d.text((10+k*500,6),title+' • '+('Mavi' if team=='ally' else 'Kırmızı'),font=ft,fill='#f4f8ff')
  if close:m=m.crop((234,49,505,206)).resize((498,289),Image.Resampling.LANCZOS)
  else:m=m.resize((498,242),Image.Resampling.LANCZOS)
  o.paste(m,(500*k,28))
 d.text((10,317),'M1 Yan Yana | Yerel oyun motoru | '+('Yavaş yakın çekim' if close else 'Normal hız'),font=small,fill='#c0c9de')
 return o
if __name__=='__main__':
 pairs={}
 for t in ['ally','enemy']:
  def ks(directory,var):return {int(p.stem) for p in (directory/'motion'/var/t).glob('*.jpg')}
  pairs[t]=sorted(ks(A,'base')&ks(B,'candidate'))
  assert len(pairs[t])>=15,pairs[t]
 f=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1000x334','-r','25','-i','-','-c:v','libx264','-crf','18','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart','m01-damage-caption.mp4']
 with subprocess.Popen(f,stdin=subprocess.PIPE) as p:
  for close in [False,True]:
   for team,idx in pairs.items():
    for i in idx:
     b=compose(team,i,close).tobytes()
     for _ in range(3 if close else 1):p.stdin.write(b)
  p.stdin.close();assert p.wait()==0
 focused=[i for i in pairs['ally'] if which('ally')['trace'][i]['overlap']]
 assert focused
 compose('ally',focused[len(focused)//2],True).save(Path(__file__).with_name('proof.webp'),quality=92)
