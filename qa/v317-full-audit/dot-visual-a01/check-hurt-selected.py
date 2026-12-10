from pathlib import Path
from PIL import Image,ImageChops,ImageDraw
import json,sys
a,b,out=map(Path,sys.argv[1:])
A,B=[json.loads((q/'checks.json').read_text()) for q in (a,b)]
assert len(A['runs'])==len(B['runs'])==12
assert {k for k in A['atlas'] if A['atlas'][k]!=B['atlas'][k]}=={'hurt'}
results=[]
for x,y in zip(A['runs'],B['runs'],strict=True):
 assert x==y
 w,t,l=x['width'],x['team'],x['lane']
 i=next(i for i,r in enumerate(x['rows']) if r['unit'][1]<3000)
 paint=x['rows'][i]['paint']
 results.append(dict(width=w,team=t,lane=l,tick=i+1,damage=3000-x['rows'][i]['unit'][1],paint=paint))
 f=f'{w}-{t}-lane{l}-{i+1:03}-hurt.webp'
 old,new=[Image.open(q/f).convert('RGB') for q in (a,b)]
 if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
  v=Image.new('RGB',(old.width,old.height*2+42),(22,27,35));d=ImageDraw.Draw(v)
  d.text((8,3),'STOK HASAR POZU',fill='white');d.text((8,old.height+24),'YENI HASAR POZU ADAYI',fill='white')
  v.paste(old,(0,21));v.paste(new,(0,old.height+42));v.save(out/f,quality=87)
(out/'selected.json').write_text(json.dumps(results,indent=2))
assert all(z['paint'] and z['paint'][-1]['state']=='hurt' and z['paint'][-1]['frame']==0 and z['paint'][-1]['team']==z['team'] for z in results),results
print('12/12 actual frame-0 hurt atlas selections at first damage; 2,880 identical simulation rows')
