from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,subprocess
p=Path(__file__).parent
fnt=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
sc=[
 ('M2 Çelik Siper','m02-caption-upper-before/motion/ally','m02-caption-upper-after/motion/ally','m02-caption','740-ally-0',(270,8,500,155),range(13,32)),
 ('M10 Düello İmzası','m10-current/motion/740-enemy-0-same','m10-caption-fix/motion/740-enemy-0-same','m10-caption','740-enemy-0-same',(300,8,600,155),range(9,33)),
]
def compose(spec,n,close):
 title,a,b,_,__,box,___=spec
 canvas=Image.new('RGB',(1000,330),'#121826');d=ImageDraw.Draw(canvas)
 for j,(base,name) in enumerate([(a,'Önce'),(b,'Düzeltme')]):
  im=Image.open(Path(base,f'{n:04}.jpg')).convert('RGB').resize((740,360),Image.Resampling.LANCZOS)
  if close:
   im=im.crop(box); k=min(498/im.width,269/im.height);im=im.resize((round(im.width*k),round(im.height*k)),Image.Resampling.LANCZOS)
  else:im=im.resize((498,242),Image.Resampling.LANCZOS)
  canvas.paste(im,(j*500+(500-im.width)//2,30));d.text((10+j*500,7),name+' / '+title,font=fnt,fill='white')
 d.text((12,305),'Gerçek yerel oyun • '+('3× yavaş yakın çekim' if close else 'normal hız'),font=fnt,fill='#b9caff')
 return canvas
if __name__=='__main__':
 ff=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1000x330','-r','25','-i','-','-c:v','libx264','-crf','17','-threads','2','-pix_fmt','yuv420p','-movflags','+faststart','m02-m10-caption.mp4']
 with subprocess.Popen(ff,stdin=subprocess.PIPE) as q:
  for close in [False,True]:
   for spec in sc:
    for n in spec[-1]:
     b=compose(spec,n,close).tobytes()
     for _ in range(3 if close else 1):q.stdin.write(b)
  q.stdin.close();assert q.wait()==0
 out=Image.new('RGB',(1000,660),'#121826')
 for j,spec in enumerate(sc):
  w=next(x for x in json.loads(Path(spec[3],'results.json').read_text()) if x['label']==spec[4])
  nums=[n for n in spec[-1] if w['trace'][n]['titleClash']]
  assert nums,spec[0]
  out.paste(compose(spec,nums[len(nums)//2],True),(0,330*j))
 out.save(p/'proof.webp',quality=90)
