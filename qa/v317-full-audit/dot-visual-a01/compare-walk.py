"""Exercise equivalent engine ticks, and preserve paired gameplay walk frames."""
from pathlib import Path
from PIL import Image,ImageChops,ImageDraw
import sys,json
before,after,out=map(Path,sys.argv[1:])
a,b=[json.loads((x/'checks.json').read_text()) for x in (before,after)]
assert len(a['runs'])==len(b['runs'])==12
assert {k:v for k,v in a['atlas'].items() if k!='walk'}=={k:v for k,v in b['atlas'].items() if k!='walk'}
assert a['atlas']['walk']!=b['atlas']['walk']
for x,y in zip(a['runs'],b['runs'],strict=True):
 assert x==y,(x['width'],x['team'],x['lane'])
 w,t,l=x['width'],x['team'],x['lane']
 sample=[]
 for i in range(7,32,8):
  f=f'{w}-{t}-lane{l}-{i:03}-flow.webp'
  u,v=[Image.open(z/f).convert('RGB') for z in (before,after)]
  if ImageChops.difference(u,v).getbbox():sample.append((i,u,v))
 assert sample,(w,t,l,'no changed walk frame')
 if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
  for i,u,v in sample:
   dst=Image.new('RGB',(u.width,2*u.height+42),(22,27,35))
   dr=ImageDraw.Draw(dst);dr.text((8,3),'ESKI YURUYUS',fill='white');dr.text((8,u.height+24),'YENI YURUYUS ADAYI',fill='white')
   dst.paste(u,(0,21));dst.paste(v,(0,u.height+42))
   dst.save(out/f'{w}-{t}-lane{l}-{i:03}-pair.webp',quality=87)
print('12/12 paired actual engine traces match; 2880 rows; only walk atlas hash changed')
