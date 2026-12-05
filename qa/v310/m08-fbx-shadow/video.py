from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,subprocess
base=Path('qa-before');cand=Path('qa-after-v4')
old=json.loads((base/'results.json').read_text());new=json.loads((cand/'results.json').read_text())
font=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
title=ImageFont.truetype(str(font),20);mini=ImageFont.truetype(str(font),14)
def frame(d,k,team,i):
 return Image.open(d/'motion'/k/team/f'{i:04}.png').convert('RGB')
def make(d,dataset,kind,team,i,close,caption):
 x=frame(d,kind,team,i);label=next(v for v in dataset if v['mode']==kind and v['team']==team and '-1-' in v['label'])
 r=label['trace'][i];w=label['width'];q=x.width/w
 bg=Image.new('RGB',(800,416),'#101321');draw=ImageDraw.Draw(bg)
 draw.text((12,7),caption,font=title,fill='#f0efff')
 if close:
  v=r['vis'] or {'x':w/2,'y':150}
  cx=v['x']+(27 if team=='ally' else -27);cy=v['y']-20
  z=(int((cx-102)*q),int((cy-47)*q),int((cx+102)*q),int((cy+47)*q))
  pix=x.crop(z).resize((780,360),Image.Resampling.LANCZOS);bg.paste(pix,(10,35))
 else:bg.paste(x.resize((w,360),Image.Resampling.LANCZOS),((800-w)//2,35))
 draw.text((12,398),f'Yerel oyun motoru | {w}×360 kadraj | '+('2,5× yavaş yakın çekim' if close else 'normal hız'),font=mini,fill='#b4bdd7')
 return bg
def panel(kind,team,center):
 a=make(base,old,kind,team,center,True,'Önce');b=make(cand,new,kind,team,center,True,'FBX adayı')
 p=Image.new('RGB',(1000,260),'#101321');p.paste(a.resize((500,260)),(0,0));p.paste(b.resize((500,260)),(500,0))
 return p
if __name__=='__main__':
 ff=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','800x416','-r','25','-i','-','-an','-c:v','libx264','-threads','2','-pix_fmt','yuv420p','-crf','17','-movflags','+faststart','m08-onizleme.mp4']
 with subprocess.Popen(ff,stdin=subprocess.PIPE) as p:
  for kind,team,label,close,indices in [
   ('basic','ally','Normal • Hançer saplaması',False,list(range(50))),
   ('soft','enemy','Özel • Gölge Kesiği',False,list(range(48))),
   ('basic','enemy','Normal • Hançer saplaması',True,[i for i in range(0,14) for _ in range(2+i%2)]),
   ('soft','ally','Özel • Gölge Kesiği',True,[i for i in range(3,27) for _ in range(2+i%2)])]:
   for d,data,name in ((base,old,'Önce'),(cand,new,'FBX')):
    for i in indices:p.stdin.write(make(d,data,kind,team,i,close,name+' | '+label).tobytes())
  p.stdin.close()
  assert p.wait()==0
 out=Image.new('RGB',(1000,1040))
 for j,(k,t,n) in enumerate([('basic','ally',3),('basic','enemy',22),('soft','ally',11),('soft','enemy',15)]):out.paste(panel(k,t,n),(0,260*j))
 out.save(Path(__file__).with_name('proof.webp'),quality=86,method=6)
