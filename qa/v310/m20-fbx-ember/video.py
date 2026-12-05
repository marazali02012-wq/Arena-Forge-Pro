from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys,json
R=Path('/tmp');out=Path(sys.argv[1]);W,H=800,384
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def fr(d,k,i,typ='movie'):return Image.open(R/f'm20-{d}-{typ}'/'motion'/k/f'{i:04}.jpg').convert('RGB')
def title(a,s):ImageDraw.Draw(a).text((13,4),s,font=ft,fill='#fff3e8')
cases=[('740-ally-0-same','Mavi',740,(170,21,438,152)),('800-enemy-1-same','Kırmızı',800,(359,58,681,200))]
with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 def crop(d,k,i,w,box,typ):
  q=fr(d,k,i,typ);z=q.width/w;q=q.crop(tuple(round(v*z) for v in box));return q.resize((376,round(q.height*376/q.width)))
 def pair(k,label,w,box,frames,typ='movie'):
  for i in frames:
   a=Image.new('RGB',(W,H),'#181417');title(a,f'M20 Alev Bekçisi · {label} · Solda önce / sağda sonra · 0,5×')
   for j,d in enumerate(('base','final')):a.paste(crop(d,k,i,w,box,typ),(11+j*397,44))
   for _ in range(2):p.stdin.write(a.tobytes())
 if (R/'m20-final-basic'/'results.json').exists():
  data=json.loads((R/'m20-final-basic'/'results.json').read_text())[0]
  i=next(k for k,t in enumerate(data['trace']) if t['normal'])
  pair('740-ally-0-same','Normal kanca',740,(192,20,419,145),range(max(0,i-7),i+11),'basic')
 for k,team,w,box in cases:
  for d,label in (('base','Önce'),('final','Sonra')):
   for i in range(5,38):
    a=Image.new('RGB',(W,H),'#181417');title(a,f'M20 Köz Zırhı · {team} · {label} · Normal hız')
    a.paste(fr(d,k,i).resize((w,360)),((W-w)//2,24));p.stdin.write(a.tobytes())
  pair(k,team,w,box,range(6,36))
 p.stdin.close();assert p.wait()==0
