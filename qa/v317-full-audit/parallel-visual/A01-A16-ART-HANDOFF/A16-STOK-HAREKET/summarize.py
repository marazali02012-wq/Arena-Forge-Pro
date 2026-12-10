from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,collections
E=Path('evidence'); T=json.loads((E/'trace.json').read_text()); assert len(T['runs'])==48
R={}; S=collections.defaultdict(list)
for r in T['runs']:
 a=r['steps']; assert r['dims'][4]=='2d' and not any(s['err'] for s in a)
 k=r['key']; sc=r['scenario']; rendered=[f for s in a for f in s['frames']]; assert rendered,k
 ev=[(i,x['hp'],x['shield'],bool(x['alive'])) for i,x in enumerate(a) if i and (x['hp'],x['shield'][0],x['alive'])!=(a[i-1]['hp'],a[i-1]['shield'][0],a[i-1]['alive'])]
 grave=[(i,x['stones']) for i,x in enumerate(a) if x['stones']]
 if sc=='walk':assert a[0]['xs'][0]!=a[-1]['xs'][0]
 if sc=='normal':assert a[-1]['attacks'][0]>0 and a[-1]['hp'][1]<a[0]['hp'][1]
 if sc=='special':assert a[-1]['hp'][1]>a[0]['hp'][1] and any(x['targetHot']>0 for x in a)
 if sc=='grave':assert not a[-1]['alive'] and grave
 R[k]=dict(events=ev,render=[len(rendered),sorted({f['rig'] for f in rendered}),sorted({f['facing'] for f in rendered}),[round(min(f['dv'] for f in rendered),3),round(max(f['dv'] for f in rendered),3)]],graveFirst=grave[0] if grave else None,graveFrames=len(grave),graveLast=grave[-1] if grave else None)
 S[sc].append(R[k]); print(k,R[k]['events'],R[k]['render'],R[k]['graveFrames'])
for w,team in ((740,'ally'),(800,'enemy')):
 P=[];f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
 for sc in ('walk','normal','special','grave'):
  k=f'{w}-{team}-L1-{sc}'; opts=sorted(E.glob(k+'-t*.webp'))
  ticks=([42,60] if sc=='walk' else [9]+[t for t,*_ in R[k]['events']][:2])
  if sc=='special':ticks=[24,next(t for t,*_ in R[k]['events'])+2,135]
  if sc=='grave':ticks=[9,R[k]['graveFirst'][0]+6,60]
  for t in ticks:
   if not opts:continue
   v=min(opts,key=lambda p:abs(int(p.stem.rsplit('-t',1)[1])-t))
   if not any(b==v for _,b in P):P.append((sc,v))
 img=Image.new('RGB',(750,136*((len(P)+1)//2)),'#172330'); d=ImageDraw.Draw(img)
 for j,(sc,v) in enumerate(P):
  x=j%2*375;y=j//2*136; d.text((x+4,y+3),f'{w} {team} | {sc} | '+v.stem.rsplit('-',1)[1],font=f,fill='white')
  img.paste(Image.open(v).resize((365,111)),(x+4,y+22))
 img.save(f'A16-STOK-{w}-{team}.webp',quality=93)
Path('SONUC.json').write_text(json.dumps(R,indent=2)+'\n')
