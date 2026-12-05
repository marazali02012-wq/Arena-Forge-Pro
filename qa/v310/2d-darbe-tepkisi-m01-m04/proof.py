from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess
D=Path('frames');D.mkdir(exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def text(d,p,t,n,c='#eef4fa',regular=False):d.text(p,t,fill=c,font=ImageFont.truetype(R if regular else F,n))
idx=0
for n,title,subtitle in [
 (1,'M1 · YAN YANA','Darbede kısa, keskin irkilme.'),
 (2,'M2 · ÇELİK SİPER','Geri yalpala, ağırlığını toparla.'),
 (3,'M3 · DONDURAN OK','Kısa geri çekilme ve buz kasılması.'),
 (4,'M4 · KOÇBAŞI İNİŞİ','Ağır darbede gövde daha fazla eğiliyor.')]:
 side='ally' if n<3 else 'enemy'
 b,c=(Path(r)/f'{n}-{side}-normal' for r in (['base','try-v2'] if n<3 else ['atlas-base','atlas-try']))
 frames=sorted(c.glob('*.png'))
 assert len(frames)>8
 for p in frames:
  o=Image.new('RGB',(976,550),'#101923');d=ImageDraw.Draw(o)
  text(d,(24,20),title,32)
  text(d,(25,66),subtitle,22,'#b9d2ea',True)
  text(d,(25,110),'MEVCUT',20)
  text(d,(506,110),'DARBE TEPKİSİ',20,'#f4d194')
  for i,f in enumerate([b/p.name,p]):
   img=Image.open(f).convert('RGB')
   cx={1:92,2:106,3:69,4:71}[n]
   m=img.crop((cx-63,15,cx+63,95)).resize((445,282),Image.Resampling.LANCZOS)
   o.paste(m,(25+i*481,142))
  text(d,(25,445),'Gerçek Arena Forge savaş karesi · Yavaş çekim',22)
  text(d,(25,486),'Hasar, itme ve ölüm kuralları aynı. Yalnızca 2D hareket değişti.',19,'#b9d2ea',True)
  for _ in range(4 if p==frames[-1] else 1):
   o.save(D/f'{idx:05d}.jpg',quality=91);idx+=1
subprocess.run(['ffmpeg','-y','-hide_banner','-loglevel','error','-framerate','10','-i',str(D/'%05d.jpg'),'-vf','fps=24','-pix_fmt','yuv420p','-c:v','libx264','-crf','18','-movflags','+faststart','Arena_Forge_Darbe_Tepkileri_M1-M4_TEST.mp4'],check=True)
