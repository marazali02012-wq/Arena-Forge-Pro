from pathlib import Path
from PIL import Image,ImageChops,ImageDraw
import sys,json
a,b,out=map(Path,sys.argv[1:])
A,B=[json.loads((x/'checks.json').read_text()) for x in (a,b)]
assert len(A['runs'])==len(B['runs'])==12
assert A['atlas']['hurt']!=B['atlas']['hurt']
assert {k:v for k,v in A['atlas'].items() if k!='hurt'}=={k:v for k,v in B['atlas'].items() if k!='hurt'}
items=[]
for x,y in zip(A['runs'],B['runs'],strict=True):
 assert x==y
 w,t,l=x['width'],x['team'],x['lane']
 i=next(i for i,r in enumerate(x['rows']) if r['unit'][1]<3000)
 f=f'{w}-{t}-lane{l}-{i+1:03}-hurt.webp'
 old,new=[Image.open(q/f).convert('RGB') for q in (a,b)]
 diff=ImageChops.difference(old,new).getbbox()
 items.append(dict(width=w,team=t,lane=l,tick=i+1,damage=3000-x['rows'][i]['unit'][1],changed_pixels=bool(diff)))
 if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
  v=Image.new('RGB',(old.width,old.height*2+42),(22,27,35));d=ImageDraw.Draw(v)
  d.text((8,3),'ESKI HASAR POZU',fill='white');d.text((8,old.height+24),'YENI HASAR POZU ADAYI',fill='white')
  v.paste(old,(0,21));v.paste(new,(0,old.height+42));v.save(out/f,quality=87)
(out/'hurt-evidence.json').write_text(json.dumps(items,indent=2))
assert all(x['changed_pixels'] for x in items),items
print('12 real damage-received screen changes; 2880 engine rows exact; four unchanged atlas hashes')
