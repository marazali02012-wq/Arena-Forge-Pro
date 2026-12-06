import os,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',19)
tiny=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def images(d,p):
 return {int(x.stem.split('-')[-1]):x for x in Path(d).glob(p+'-*.png')}
def layout(a,b,step,title):
 out=Image.new('RGB',(740,788),'#171922');q=ImageDraw.Draw(out)
 q.text((16,8),'ALEV GERİ TEPMESİ  ·  '+title+('  ·  YAVAŞ ÇEKİM' if step<24 else ''),fill='#f9e8d6',font=f)
 q.text((614,12),f'{.04*(step+1):05.2f} sn',fill='#f0cb9c',font=tiny)
 q.text((16,38),'ÖNCE',fill='#eadbd5',font=tiny)
 q.text((16,420),'SONRA  ·  GERÇEK 3B',fill='#ffac62',font=tiny)
 for j,x in enumerate([a,b]):
  im=Image.open(x).convert('RGB').resize((740,360),Image.Resampling.LANCZOS)
  out.paste(im,(0,58+j*382))
 return out
for mode,p,d1,d2 in [('NORMAL','ally-1-7-740-preview','film-old','film-new'),('DÜŞÜK','enemy-2-7-800-preview','film-old-low','film-new-low')]:
 a,b=images(d1,p),images(d2,p);assert sorted(a)==sorted(b) and len(a)>=28,(d1,len(a),len(b))
 a=sorted(a.items());work=Path(d2)/'frames';work.mkdir(exist_ok=True)
 for j,(t,x) in enumerate(a):layout(x,b[t],t,mode).save(work/f'{j:03}.png')
 hold=Path(d2)/'timeline.txt'
 hold.write_text(''.join(f"file 'frames/{i:03}.png'\nduration {max(.04,(a[i+1][0]-t)*(.075 if t<24 else .046)) if i+1<len(a) else .32:.3f}\n" for i,(t,_) in enumerate(a))+f"file 'frames/{len(a)-1:03}.png'\n")
 media=Path(d2)/'part.mp4'
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(hold),'-vf','fps=15,format=yuv420p','-threads','2','-c:v','libx264','-crf','22',str(media)],check=True)
 # Horizontal strip with physical centre, burst, sustain and expiry, for checked-in QA.
 w=360;h=170;strip=Image.new('RGB',(w*3,(h+24)*2),'#171922')
 z=ImageDraw.Draw(strip)
 for i,t in enumerate((4,12,19)):
  _,x=min(a,key=lambda tx:abs(tx[0]-t))
  ix=int(x.stem.split('-')[-1])
  for j,y in enumerate([x,b[ix]]):
   z.text((w*i+12,j*(h+24)+4),('ÖNCE','3B')[j]+f'  ·  {(.04*(ix+1)):.2f} s',fill='#f6e8d0',font=tiny)
   im=Image.open(y).convert('RGB')
   cx,cy=int(im.width*(.23 if mode=='NORMAL' else .77)),int(im.height*(.43 if mode=='NORMAL' else .58))
   im=im.crop((max(0,cx-255),cy-115,min(im.width,cx+255),cy+145)).resize((w,h),Image.Resampling.LANCZOS)
   strip.paste(im,(w*i,(h+24)*j+24))
 strip.save(('NORMAL' if mode=='NORMAL' else 'LOW')+'.webp',quality=83)
Path('preview.txt').write_text("file 'film-new/part.mp4'\nfile 'film-new-low/part.mp4'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','preview.txt','-c','copy','-movflags','+faststart','Alev-Geri-Tepmesi-once-sonra.mp4'],check=True)
