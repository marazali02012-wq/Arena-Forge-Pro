from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,subprocess
t=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
s=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
a=Path('gait-current');b=Path('gait-cold-candidate');card='af37_kilicli_asker'
def setup(path,team):
 return next(o for o in json.loads((path/'results.json').read_text()) if o['card']==card and o['team']==team and o['lane']==1)
def panel(team,i,zoom):
 o=Image.new('RGB',(1000,336),'#151c32');d=ImageDraw.Draw(o)
 for j,(p,title) in enumerate([(a,'Önce'),(b,'Sabitlenen ilk basış')]):
  f=setup(p,team)['trace'][i*2]
  img=Image.open(p/'motion'/card/team/f'{i:04}.jpg').convert('RGB')
  img=img.resize((740,360))
  d.text((10+j*500,7),title,font=t,fill='white')
  if zoom:
   x=f['renderedX'];y=f['groundY'];img=img.crop((int(x-42),int(y-63),int(x+50),int(y+12))).resize((358,292))
   o.paste(img,(j*500+71,33))
  else:o.paste(img.resize((496,241)),(j*500+2,33))
 d.text((10,318 if not zoom else 321),('Mavi' if team=='ally' else 'Kırmızı')+' takım | '+('yakın, 4× yavaş' if zoom else 'normal hız, gerçek oyun'),font=s,fill='#c9d7ee')
 return o
f=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1000x336','-r','25','-i','-','-c:v','libx264','-crf','18','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart','m01-first-step.mp4']
with subprocess.Popen(f,stdin=subprocess.PIPE) as p:
 for z in [False,True]:
  for team in ['ally','enemy']:
   for i in range(0,12 if z else 34):
    frame=panel(team,i,z).tobytes()
    for _ in range(8 if z else 2):p.stdin.write(frame)
 p.stdin.close();assert p.wait()==0
panel('ally',2,True).save(Path(__file__).with_name('gait-proof.webp'),quality=87)
