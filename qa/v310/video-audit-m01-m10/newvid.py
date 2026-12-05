import subprocess
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
title=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
def make(name,paths,caption):
 with subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','800x392','-r','25','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-threads','2','-movflags','+faststart',name+'.mp4'],stdin=subprocess.PIPE) as p:
  for path in paths:
   for f in sorted(Path(path).glob('*.jpg')):
    im=Image.open(f).convert('RGB')
    w=round(im.width/im.height*360)
    o=Image.new('RGB',(800,392),'#131724');o.paste(im.resize((w,360),Image.Resampling.LANCZOS),((800-w)//2,32))
    ImageDraw.Draw(o).text((10,6),caption+(' / Kırmızı' if 'enemy' in path else ' / Mavi'),fill='white',font=title)
    p.stdin.write(o.tobytes())
  p.stdin.close();assert p.wait()==0
make('m02',['m02-current/motion/ally','m02-current/motion/enemy'],'M2 Çelik Siper • Gerçek oyun')
make('m10',['m10-current/motion/740-ally-0-same','m10-current/motion/800-enemy-1-same'],'M10 Düello İmzası • Gerçek oyun')
