from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys,subprocess
W,H=800,384
p=Path('/tmp');out=Path(sys.argv[1]);ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
def fr(d,i):return Image.open(p/d/'ally-0-hit'/f'{i:04}.jpg').convert('RGB')
def txt(im,s,x=14,y=4):ImageDraw.Draw(im).text((x,y),s,font=ft,fill='#f9e0b1')
roots=['m23-stock','m23-v3-tests']
with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as pr:
 for d,title in zip(roots,('Önce','Sonra')):
  for i in range(26,70):
   im=Image.new('RGB',(W,H),'#201b1a');txt(im,'M23 · Kehribar Muhafaza · '+title);im.paste(fr(d,i).resize((740,360)),(30,23));pr.stdin.write(im.tobytes())
 for i in range(28,70):
  im=Image.new('RGB',(W,H),'#201b1a');txt(im,'M23 · Kehribar Muhafaza · Solda önce / sağda sonra · 0,5×')
  for j,d in enumerate(roots):
   m=fr(d,i);s=m.width/740;m=m.crop(tuple(round(x*s) for x in (93,24,476,180)));m=m.resize((377,154),Image.Resampling.LANCZOS);im.paste(m,(12+j*395,40))
  if i in (43,47,51,61,67):im.save(out.parent/f'm23-compare-{i}.jpg',quality=86)
  for _ in range(2):pr.stdin.write(im.tobytes())
 pr.stdin.close();assert pr.wait()==0
