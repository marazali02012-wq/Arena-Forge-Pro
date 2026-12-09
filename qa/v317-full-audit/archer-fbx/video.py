from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys,io
old,new,out=map(Path,sys.argv[1:4])
frames=range(6,46,2)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
with subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','image2pipe','-vcodec','png','-r','9','-i','-','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',str(out)],stdin=subprocess.PIPE) as f:
 for w,box in [(740,(195,87,382,172)),(800,(404,87,591,172))]:
  for i in list(frames)*2:
   im=Image.new('RGB',(768,214),'#131c2b')
   d=ImageDraw.Draw(im)
   d.text((12,10),'ÖNCE · mevcut hareket',fill='white',font=font)
   d.text((395,10),'SONRA · eski FBX paketi',fill='#b7efcd',font=font)
   for n,folder in enumerate((old,new)):
    src=Image.open(folder/f'{w}-{i:03d}.jpg')
    im.paste(src.crop(box).resize((374,170),Image.Resampling.LANCZOS),(5+384*n,35))
   buf=io.BytesIO();im.save(buf,format='PNG');f.stdin.write(buf.getvalue())
 f.stdin.close()
 if f.wait():raise SystemExit(f.returncode)
