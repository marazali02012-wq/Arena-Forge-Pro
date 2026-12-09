from PIL import Image,ImageChops,ImageDraw,ImageFont
from pathlib import Path
import json,sys
t=Path(sys.argv[1])
a=Image.new('RGB',(720,550),'#172438')
f=ImageFont.truetype('DejaVuSans.ttf',15); draw=ImageDraw.Draw(a); runs=[]
for r,(w,team) in enumerate(((740,'ally'),(800,'enemy'))):
 bs=[t/variant/'qa'/'arena'/team for variant in ('before','after')]
 old,new=[json.loads((b/f'trace-{w}.json').read_text()) for b in bs]
 assert old==new, (w,team)
 z=new['after']; hit=[i for i in range(1,len(z)) if z[i]['e'] and z[i-1]['e'] and z[i]['e'][1]<z[i-1]['e'][1]]
 assert hit==[217] and z[217]['pose'][0]=='strike'
 normal=[Image.open(b/f'{w}-1-060.png').convert('RGB') for b in bs]
 # Screenshot can include independent CSS paint; minion-centered walk crop must match.
 x,y=z[60]['pose'][3:5]; q=(int(x)-50,int(y)-63,int(x)+50,int(y)+5)
 assert not ImageChops.difference(*(v.crop(q) for v in normal)).getbbox(), (w,team,'walk changed')
 for c,(variant,b) in enumerate(zip(('Önce','Zemin hizası adayı'),bs)):
  x,y=z[217]['pose'][3:5]; x=int(x);y=int(y)
  im=Image.open(b/f'{w}-1-217.png').convert('RGB').crop((x-85,y-90,x+85,y+25)).resize((340,230),Image.Resampling.NEAREST)
  ox=360*c;oy=272*r
  draw.text((ox+8,oy+7),f'{w}×360 {"Dost" if team=="ally" else "Rakip"} · {variant}',font=f,fill='#fff')
  a.paste(im,(ox+6,oy+30))
 runs.append(dict(width=w,team=team,hit_frame=217,hit_delta=z[216]['e'][1]-z[217]['e'][1],source_pose=z[217]['pose'],exact_trace_same=True,walk_crop_same=True))
# Record the other viewport/team combinations without repasting.
for w,team in ((800,'ally'),(740,'enemy')):
 old,new=[json.loads((t/v/'qa'/'arena'/team/f'trace-{w}.json').read_text()) for v in ('before','after')]
 assert old==new
 z=new['after']; assert z[217]['impact']==1 and z[216]['e'][1]-z[217]['e'][1]==19
 runs.append(dict(width=w,team=team,exact_trace_same=True,hit_frame=217,hit_delta=19))
(t/'yer-temasi-sonuc.json').write_text(json.dumps(runs,indent=2)+'\n')
a.save(t/'Ork-Zemin-Once-Sonra.webp',quality=86)
print('PASS',len(runs))
