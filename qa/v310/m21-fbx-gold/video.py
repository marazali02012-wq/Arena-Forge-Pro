from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys,json
root=Path('/tmp');out=Path(sys.argv[1]);W,H=800,384
ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def fr(d,k,i,typ='movie'):return Image.open(root/f'm21-{d}-{typ}'/'motion'/k/f'{i:04}.jpg').convert('RGB')
def title(a,s):ImageDraw.Draw(a).text((13,4),s,font=ft,fill='#fff4dd')
cases=[('740-ally-0-same','Mavi',740,(160,20,448,149)),('800-enemy-1-same','Kırmızı',800,(350,56,671,198))]
with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','19','-threads','2','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as p:
 def pair(k,label,w,box,seq,typ='movie'):
  for i in seq:
   a=Image.new('RGB',(W,H),'#1b191d');title(a,f'M21 · {label} · Solda önce / sağda sonra · 0,5×')
   for j,d in enumerate(('base','v4')):
    q=fr(d,k,i,typ);z=q.width/w;q=q.crop(tuple(round(v*z) for v in box))
    a.paste(q.resize((376,round(q.height*376/q.width))),(12+j*395,46))
   for _ in range(2):p.stdin.write(a.tobytes())
 data=json.loads((root/'m21-v4-basic'/'results.json').read_text())[0]
 i=next(k for k,t in enumerate(data['trace']) if t['normal'])
 pair('740-ally-0-same','Normal kılıç',740,(195,20,424,141),range(max(0,i-6),i+10),'basic')
 for k,team,w,box in cases:
  for d,label in (('base','Önce'),('v4','Sonra')):
   for i in range(7,43):
    a=Image.new('RGB',(W,H),'#1b191d');title(a,f'M21 Altın Nöbet · {team} · {label} · Normal hız')
    a.paste(fr(d,k,i).resize((w,360)),((W-w)//2,23));p.stdin.write(a.tobytes())
  pair(k,team,w,box,range(13,39))
 for i in range(115,138):
  a=Image.new('RGB',(W,H),'#1b191d');title(a,'M21 Altın Nöbet · Dört saniye sonunda doğal çatlama')
  a.paste(fr('v4','740-ally-0-same',i).resize((740,360)),(30,23));p.stdin.write(a.tobytes())
 p.stdin.close();assert p.wait()==0
