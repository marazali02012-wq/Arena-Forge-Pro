from pathlib import Path
import numpy as np,json
from PIL import Image,ImageDraw,ImageFont
F=Path('proof'); F.mkdir(exist_ok=True)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
out={}
frames=[('advance',170,'son yuruyus anlari'),('advance',172,'ilk normal saldiri pozu'),('advance',180,'gercek normal isabet'),('charge',60,'ozel oncesi yuruyus'),('charge',62,'ozel ilk poz'),('charge',130,'cekme ve gercek isabet'),('grave',24,'eski mezar')]
for w,team in ((740,'ally'),(740,'enemy'),(800,'ally'),(800,'enemy')):
 sheet=Image.new('RGB',(814,156*len(frames)),'#172330')
 d=ImageDraw.Draw(sheet)
 for i,(case,t,label) in enumerate(frames):
  for j,variant in enumerate(('previous-art','new-art')):
   p=Path(variant,f'{w}-{team}-L1-{case}-t{t:03}.webp')
   im=Image.open(p).convert('RGB');row=np.asarray(im).astype('int16');n=im.width
   if case=='advance' and t in (170,172):
    lo,hi=(.512,.66) if team=='ally' else (.34,.488)
    a=row[105:180,int(n*lo):int(n*hi)];R,G,B=[a[:,:,i] for i in range(3)]
    mask=(B>G+10)&(R>G+12)&(B>R-23)&(B<180)
    z=np.nonzero(mask)[0]; assert len(z)>0
    out[f'{w}-{team}-{variant}-{t}']=[int(z.min()+105),round(float(np.quantile(z,.05)+105),1),round(float(np.median((B-G)[mask])),1)]
   raw=im.crop((int(n*.255),80,int(n*.745),315))
   x=j*407
   d.text((x+6,i*156+5),('ONCE' if j==0 else 'YENI')+f' | {w} {team} | {label} t{t}',font=font,fill='white')
   sheet.paste(raw.resize((402,127)),(x+3,i*156+23))
 sheet.save(F/f'A01-32-{w}-{team}-gecis.webp',quality=92)
(F/'YELE-ROI.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
