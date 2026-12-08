#!/usr/bin/env python3
"""Paired stop and fight: compare near-ground sliding, not whole-body displacement."""
import json,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
data=[]
img=Image.new('RGB',(800,544),'#13212d')
draw=ImageDraw.Draw(img)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
for r,w in enumerate((740,800)):
 old,new=[json.loads(Path(f'{tag}-{w}/clip.json').read_text()) for tag in ('old','final')]
 assert len(old)==len(new)==113
 keys='phase enemyStun effects quake t hp enemyHp x enemyX facing hits'.split()
 assert all(all(a[k]==b[k] for k in keys) and a['kind']==b['kind']=='af37_tas_devi' and not a['err'] and not b['err'] for a,b in zip(old,new))
 start=next(i for i in range(8,len(old)) if old[i]['x']==old[i-1]['x'])
 assert start==next(i for i in range(8,len(new)) if new[i]['x']==new[i-1]['x'])
 assert all(a['feet']==b['feet'] for a,b in zip(old[:start],new[:start]))
 stop=next(i for i in range(start+1,len(old)) if old[i]['x']!=old[start]['x']) if any(a['x']!=old[start]['x'] for a in old[start+1:]) else len(old)
 assert stop-start>=14
 lo,hi=start,start+13
 ground=[max(p['feet'][k][1] for p in old[hi-2:hi+4]) for k in range(2)]
 def metrics(run):
  dist=[0.,0.]
  for i in range(lo,hi):
   for k in range(2):
    x0,y0=run[i-1]['feet'][k];x1,y1=run[i]['feet'][k]
    if min(y0,y1)>=ground[k]-.8:dist[k]+=abs(x1-x0)
  return {'near_ground_total_px':round(sum(dist),4),'by_foot':dist,'max_lift_px':max(ground[k]-p['feet'][k][1] for p in run[lo:hi] for k in range(2))}
 before,after=metrics(old),metrics(new)
 assert after['near_ground_total_px']<before['near_ground_total_px'],(w,before,after)
 assert before['near_ground_total_px']>=4 and after['max_lift_px']<10,(w,before,after)
 assert all(max(p['feet'][k][1]-ground[k] for k in range(2))>=-.8 for p in new[lo:hi]),(w,'both feet lifted')
 data.append({'width':w,'frames':len(old),'stop_frame':start,'sample_interval_ms':40,'old':before,'new':after,'walk_before_stop_equal':True,'mechanics_equal':keys})
 for y,(name,trace,label) in enumerate((('old',old,'Önce'),('final',new,'Aday'))):
  for j,i in enumerate((28,30,32,34,36)):
   pos=trace[i]['vis'];x=round(pos['x']);yi=round(pos['y'])
   f=Image.open(f'{name}-{w}/{i:03}.jpg').crop((x-45,yi-43,x+45,yi+20)).resize((154,108))
   at=(j*160,(r*2+y)*136);draw.text((at[0]+4,at[1]+1),f'{w} {label} · {i}',font=font,fill='white')
   img.paste(f,(at[0]+3,at[1]+23))
img.save('AYAK-KARSILASTIRMA.webp',quality=80)
print(json.dumps(data,indent=2))
