import sys,json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
t=Path(sys.argv[1]);old=Path(sys.argv[2]); report=[]
a=Image.new('RGB',(740,565),'#1a2737');d=ImageDraw.Draw(a);f=ImageFont.truetype('DejaVuSans.ttf',15)
for team in ('ally','enemy'):
 assert (t/f'arena-{team}.status').read_text().strip()=='0'
 for w in (740,800):
  base=old/'before'/'qa'/'arena'/team
  fixed=t/'arena'/'qa'/'arena'/team
  o,n=[json.loads((p/f'trace-{w}.json').read_text()) for p in (base,fixed)]
  assert o==n,(team,w)
  rows=n['after'];assert rows[216]['e'][1]-rows[217]['e'][1]==19 and rows[217]['impact']==rows[217]['fx']==1
  report.append(dict(width=w,team=team,exact_trace=True,damage=19,hit=217))
  if (team,w) not in (('ally',740),('enemy',800)):continue
  r=int(team=='enemy')
  for c,(pa,label) in enumerate([(old/'after'/'qa'/'arena'/team,'Önce · zemin adayı'),(fixed,'Sonra · omuz adayı')]):
   im=Image.open(pa/f'{w}-1-217.png').convert('RGB');x,y=map(round,rows[217]['pose'][3:5])
   crop=im.crop((x-84,y-98,x+84,y+25)).resize((336,246),Image.Resampling.NEAREST)
   d.text((370*c+10,280*r+7),f'{w}×360 · {label}',font=f,fill='#fff')
   a.paste(crop,(370*c+10,280*r+31))
(t/'arena-sonuc.json').write_text(json.dumps(report,indent=2)+'\n')
a.save(t/'SAHA.webp',quality=88)
print('PASS',len(report))
