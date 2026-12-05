from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys
W,H=800,386
root=Path('/tmp')
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
scenes=[('740-ally-0-same',740,(150,12,519,164),'Mavi'),('800-enemy-1-same',800,(262,56,661,214),'Kırmızı')]
def fr(r,k,i):
 return Image.open(root/r/'motion'/(k.replace('-same','-full') if r=='m24-v2-matrix' else k)/f'{i:04}.jpg').convert('RGB')
def txt(im,s):ImageDraw.Draw(im).text((13,3),s,font=ft,fill='#e5f4ff')
p=Path(sys.argv[1])
with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-movflags','+faststart',str(p)],stdin=subprocess.PIPE) as out:
 for k,w,box,side in scenes:
  dirs=('m24-stock-full','m24-v2-matrix')
  for d,when in zip(dirs,('Önce','Sonra')):
   for i in range(4,46):
    c=Image.new('RGB',(W,H),'#172333');txt(c,f'M24 Kutup Çatlağı · {side} takım · {when} · Normal hız')
    c.paste(fr(d,k,i).resize((w,360)),((W-w)//2,23));out.stdin.write(c.tobytes())
  for i in range(9,36):
   c=Image.new('RGB',(W,H),'#172333');txt(c,f'M24 Kutup Çatlağı · {side} · Solda önce / sağda sonra · 0,5×')
   for ix,d in enumerate(dirs):
    a=fr(d,k,i);s=a.width/w;item=a.crop(tuple(round(b*s) for b in box));item=item.resize((377,round(item.height*377/item.width)),Image.Resampling.LANCZOS)
    c.paste(item,(12+398*ix,43))
   for _ in range(2):out.stdin.write(c.tobytes())
   if i in (13,20,24,29):c.save(p.parent/f'm24-{side}-{i}.jpg',quality=87)
 out.stdin.close();assert out.wait()==0
