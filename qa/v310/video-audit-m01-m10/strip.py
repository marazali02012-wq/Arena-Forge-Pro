import subprocess,io,json
from pathlib import Path
from PIL import Image,ImageDraw
for p in sorted(Path('.').glob('m*.mp4')):
 d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]).strip())
 out=Image.new('RGB',(1260,920),'#191d2b')
 for i in range(12):
  t=(.12+i*.976)*d/12
  raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',p,'-frames:v','1','-vf','scale=416:-1','-threads','1','-f','image2pipe','-codec:v','png','-'])
  if not raw:continue
  a=Image.open(io.BytesIO(raw));x,y=i%3*420,i//3*230
  out.paste(a,(x,y));ImageDraw.Draw(out).text((x+7,y+219),p.stem+f'  {t:.2f} sn',fill='white')
 out.save(p.with_suffix('.jpg'),quality=93)
 print(p,d,flush=True)
