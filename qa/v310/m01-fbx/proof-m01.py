from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,subprocess,sys
out=Path(sys.argv[1]);W,H=920,586
font=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def title(d,xy,s,z=22,c='#dcdddf',b=False):d.text(xy,s,fill=c,font=font(z,b))
data=json.loads((out/'results.json').read_text())
def run(variant,team):return next(x for x in data[variant] if x['label']==f'{variant}-740-{team}-1')
def still(variant,team,at):
 return out/'motion'/variant/team/f'{at:04d}.png'
def frames(team):
 rows=run('candidate',team)['trace'];t=[h['time'] for h in rows[-1]['hits'] if h['kind']=='skill']
 i,j=[next(k for k,r in enumerate(rows) if abs(r['t']-x)<1e-6) for x in t[:2]]
 return rows,i,j
def board():
 a=Image.new('RGB',(1280,1030),'#111620');d=ImageDraw.Draw(a)
 title(d,(25,15),'Arena Forge  ·  M01  Kılıçlı Asker',35,b=True)
 for half,team in enumerate(('ally','enemy')):
  rows,i,j=frames(team)
  for col,(when,label) in enumerate(zip([i-4,i,j,j+2],['Hazırlık','1. isabet','2. isabet','Toparlanma'])):
   x=22+col*313;y=78+half*463
   title(d,(x,y),('Mavi' if team=='ally' else 'Kırmızı')+' · '+label,17,b=True)
   for v,k in enumerate(('base','candidate')):
    yy=y+33+v*199
    img=Image.open(still(k,team,when)).convert('RGB')
    a.paste(img.resize((294,144),Image.Resampling.LANCZOS),(x,yy+24))
    title(d,(x,yy),'ORİJİNAL' if v==0 else 'FBX ADAYI',16,('#aeb9cb' if v==0 else '#78dcb6'),True)
 a.save('M01_Gorsel_Denetim.jpg',quality=90)
def film():
 temp=out/'video';temp.mkdir(exist_ok=True)
 n=0
 for team in ('ally','enemy'):
  rows,i,j=frames(team)
  for at in range(i-7,j+9):
   b=still('base',team,at);c=still('candidate',team,at)
   if not b.is_file() or not c.is_file():continue
   a=Image.new('RGB',(W,H),'#111620');d=ImageDraw.Draw(a)
   title(d,(22,20),'M01  KILIÇLI ASKER  /  YAN YANA',32,b=True)
   title(d,(23,69),('Mavi taraf' if team=='ally' else 'Kırmızı taraf')+' · Kontrollü savaş · Yavaş çekim',21,c='#acb6c8')
   for col,(label,p) in enumerate([('ORİJİNAL',b),('FBX ADAYI',c)]):
    x=22+col*449;title(d,(x,124),label,22,b=True)
    crop=(79,0,220,108) if team=='ally' else (0,0,141,108)
    a.paste(Image.open(p).convert('RGB').crop(crop).resize((426,326),Image.Resampling.LANCZOS),(x,156))
   title(d,(25,498),'Hazırlık' if at<i else '1. vuruş · Göğüs tepkisi' if at<j else '2. vuruş · Baş tepkisi',26,c='#78dcb6',b=True)
   title(d,(25,541),'Orijinal 2D çizim ve iki gerçek hasar anı korunur.',19,c='#acb6c8')
   a.save(temp/f'{n:04}.jpg',quality=91);n+=1
 assert n>=20
 subprocess.run(['ffmpeg','-y','-v','error','-threads','2','-framerate','10','-i',str(temp/'%04d.jpg'),'-vf','fps=24,tpad=start_mode=clone:start_duration=0.4:stop_mode=clone:stop_duration=0.55','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-movflags','+faststart','M01_FBXTEN_2D_Once_Sonra.mp4'],check=True)
 print(n)
board(); film()
