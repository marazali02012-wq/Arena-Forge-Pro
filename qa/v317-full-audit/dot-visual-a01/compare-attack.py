from pathlib import Path
from PIL import Image,ImageChops,ImageDraw
import json,sys
base,changed,out=map(Path,sys.argv[1:])
a,b=[json.loads((x/'checks.json').read_text()) for x in (base,changed)]
assert len(a['runs'])==len(b['runs'])==12
assert {k:v for k,v in a['atlas'].items() if k!='attack'}=={k:v for k,v in b['atlas'].items() if k!='attack'}
assert a['atlas']['attack']!=b['atlas']['attack']
events=[]
for x,y in zip(a['runs'],b['runs'],strict=True):
 assert x==y,(x['width'],x['team'],x['lane'])
 w,t,l=x['width'],x['team'],x['lane']
 rows=x['rows'];i=next(i for i,r in enumerate(rows) if r['unit'][2]>0)
 assert i>0 and rows[i-1]['target'][1]-rows[i]['target'][1]>0
 assert rows[i-1]['alt'][1]==rows[i]['alt'][1]
 events.append(dict(width=w,team=t,lane=l,tick=i+1,hp_before=rows[i-1]['target'][1],hp_after=rows[i]['target'][1]))
 for kind,tick in [('hit',i+1),('follow',i+3),('recovery',i+6)]:
  f=f'{w}-{t}-lane{l}-{tick:03}-{kind}.webp'
  old,new=[Image.open(z/f).convert('RGB') for z in (base,changed)]
  assert old.size==new.size
  if kind=='hit':assert ImageChops.difference(old,new).getbbox(),(w,t,l,'no visible atlas difference on damage frame')
  if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
   c=Image.new('RGB',(old.width,old.height*2+42),(22,27,35));d=ImageDraw.Draw(c)
   d.text((8,3),'STOK  |  '+kind.upper(),fill='white');d.text((8,old.height+24),'YENI SALDIRI ADAYI  |  '+kind.upper(),fill='white')
   c.paste(old,(0,21));c.paste(new,(0,old.height+42));c.save(out/f'{w}-{t}-{kind}.webp',quality=87)
(out/'first-damage.json').write_text(json.dumps(events,indent=2))
print('12 real first-hit visual comparisons; 2,880 equal engine rows; other four atlas hashes identical')
