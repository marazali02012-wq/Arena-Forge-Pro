from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys,json
D,O=map(Path,sys.argv[1:3]);W,H=1000,306
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
F=ImageFont.truetype(font,18);G=ImageFont.truetype(font,14)
names={29:'M29 Kök Titanı',28:'M28 Lav Golemi',27:'M27 Kristal Golem'}
boxes={'740-0-ally-full':(111,5,453,169),'800-1-enemy-full':(306,35,691,231)}
raws=['old','new']
def shot(n,k,side,i):
 p=D/str(n)/k
 r=Image.open(p/side/f'{i:04}.jpg').convert('RGB')
 w=int(side.split('-')[0]);r=r.resize((w,360),Image.Resampling.LANCZOS).crop(boxes[side])
 scale=min(484/r.width,240/r.height)
 return r.resize((round(r.width*scale),round(r.height*scale)),Image.Resampling.LANCZOS)
def pair(n,side,i):
 im=Image.new('RGB',(W,H),'#161718');d=ImageDraw.Draw(im)
 team='Mavi, üst şerit' if 'ally' in side else 'Kırmızı, orta şerit'
 d.text((13,6),f'{names[n]}  ·  {team}',font=F,fill='#f8eddd')
 for j,(k,label) in enumerate(zip(raws,['Önceki aday','Güçlendirilmiş aday'])):
  d.text((13+j*500,38),label,font=G,fill='#d9e4e6')
  im.paste(shot(n,k,side,i),(8+j*500,60))
 return im
frames=0
board=Image.new('RGB',(W,6*H),'#161718')
with subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{W}x{H}','-framerate','25','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-threads','2','-movflags','+faststart',str(O)],stdin=subprocess.PIPE) as p:
 for j,n in enumerate((29,28,27)):
  results=json.loads((D/str(n)/'old'/'results.json').read_text())
  for k,side in enumerate(boxes):
   rows=next(z['trace'] for z in results if z['label']==side)
   if n==29:
    hit=next(i for i,z in enumerate(rows) if any(u[0]!=1 and u[4]>z['t'] for u in z['units']))
   else:
    hit=next(i for i,z in enumerate(rows) if z['hits'])
   board.paste(pair(n,side,hit+(4 if n==29 else 2)),(0,(2*j+k)*H))
   start=max(0,hit-(7 if n==27 else 6))
   end=min(len(rows),hit+(55 if n==28 else 22))
   for i in range(start,end):
    im=pair(n,side,i)
    payload=im.tobytes()
    for _ in range(1 if n==28 else 2):
     p.stdin.write(payload);frames+=1
 p.stdin.close();assert p.wait()==0
board.save(O.with_suffix('.jpg'),quality=88,optimize=True)
print(frames)
