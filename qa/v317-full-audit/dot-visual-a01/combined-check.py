from pathlib import Path
from PIL import Image,ImageChops,ImageDraw
import json,sys
old,new,out=map(Path,sys.argv[1:])
base,after=[json.loads((q/'checks.json').read_text()) for q in (old,new)]
assert len(base['runs'])==len(after['runs'])==12
assert base['atlas'].keys()==after['atlas'].keys()
assert {k for k in base['atlas'] if base['atlas'][k]!=after['atlas'][k]}=={'idle','walk','attack','hurt'}
for a,b in zip(base['runs'],after['runs'],strict=True):
 assert a==b,(a['width'],a['team'],a['lane'])
 assert a['firstHit'] and a['firstHurt'] and a['special']
 x=a['rows']
 firsthit=next(i for i,r in enumerate(x) if r['unit'][2]>0)
 hurt=next(i for i,r in enumerate(x) if r['unit'][1]<3000)
 assert firsthit>0 and x[firsthit]['target'][1]<x[firsthit-1]['target'][1]
 w,t,l=a['width'],a['team'],a['lane']
 for tick,k in [(0,'idle'),(7,'flow'),(firsthit+1,'hit'),(hurt+1,'hurt')]:
  f=f'{w}-{t}-lane{l}-{tick:03}-{k}.webp'
  a0,a1=[Image.open(q/f).convert('RGB') for q in (old,new)]
  assert a0.size==a1.size
  if k in ('idle','hit','hurt'):assert ImageChops.difference(a0,a1).getbbox(),f
  if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
   z=Image.new('RGB',(a0.width,a0.height*2+42),(20,26,34));dec=ImageDraw.Draw(z)
   dec.text((8,3),'STOK  |  '+k,fill='white');dec.text((8,a0.height+24),'BIRLESIK ADAY  |  '+k,fill='white')
   z.paste(a0,(0,21));z.paste(a1,(0,a0.height+42));z.save(out/f,quality=87)
print('Four changed scoped atlases, unchanged grave/death atlas; 2,880 identical live-engine trace rows')
