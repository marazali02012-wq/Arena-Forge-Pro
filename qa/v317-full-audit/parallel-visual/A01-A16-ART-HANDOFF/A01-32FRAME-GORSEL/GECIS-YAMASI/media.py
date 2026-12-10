from pathlib import Path
import subprocess as s,json,hashlib
from zipfile import ZipFile, ZIP_DEFLATED
P=Path('/tmp/afp-a01-bridge-ab');O=P/'proof';font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def ff(*args):
 s.run(['ffmpeg','-nostdin','-v','error','-y','-threads','1','-filter_complex_threads','1',*args],check=True)
v=[]
for key,ts,name in [('740-enemy-L1-advance',range(165,181),'NORMAL SALDIRI'),('800-ally-L1-charge',range(55,73),'GOLGE CENESI')]:
 args=[]
 for k in ('before','after'):
  d=O/(key+'-'+k);d.mkdir(exist_ok=True)
  for i,t in enumerate(ts):
   out=d/f'{i:03}.webp'
   if not out.exists():out.symlink_to(P/k/f'{key}-t{t:03}.webp')
  args+=['-framerate','125/8','-i',str(d/'%03d.webp')]
 vf=f"[0:v]crop=iw*.59:ih*.36:iw*.21:ih*.18,scale=400:146[a];[1:v]crop=iw*.59:ih*.36:iw*.21:ih*.18,scale=400:146[b];[a][b]hstack,pad=800:180:0:34:color=0x142034,drawtext=fontfile={font}:text='ONCE | {name}':x=7:y=7:fontsize=16:fontcolor=white,drawtext=fontfile={font}:text='GECIS YAMASI | 0.25x':x=408:y=7:fontsize=16:fontcolor=white"
 out=O/(key+'.mp4')
 ff(*args,'-filter_complex',vf,'-r','30','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',str(out));v.append(out)
concat=O/'concatenate.txt'; concat.write_text(''.join("file '"+x.name+"'\n" for x in v))
movie=O/'A01-gecis-yamasi-oyun-ici-AB.mp4'
ff('-f','concat','-safe','0','-i',str(concat),'-c','copy','-movflags','+faststart',str(movie));ff('-i',str(movie),'-f','null','-')
Pz=O/'A01-gecis-yamasi-oyun-ici-AB.zip'
with ZipFile(Pz,'w',compression=ZIP_DEFLATED) as z:
 for n in ['fixture.js','run.py','compare.py','media.py']:z.write(n,n)
 for n in [*O.glob('*.webp'),O/'SONUC.json',movie]:z.write(n,n.name)
 for p in [P/'before'/'trace.json',P/'after'/'trace.json']:z.write(p,p.relative_to(P))
with ZipFile(Pz) as z: assert z.testzip() is None
for x in (movie,Pz):print(x.name,x.stat().st_size,hashlib.sha256(x.read_bytes()).hexdigest())
