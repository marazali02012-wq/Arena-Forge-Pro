import json,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageChops
B,A=map(Path,sys.argv[1:3]); d0=json.loads((B/'trace.json').read_text());d1=json.loads((A/'trace.json').read_text())
assert set(d0['rows'])==set(d1['rows'])
special=[]; controls=0; ticks=0
for k,left in d0['rows'].items():
 right=d1['rows'][k]; assert len(left)==len(right)
 for old,new in zip(left,right):
  aa,bb=old.pop('arrow'),new.pop('arrow')
  assert old==new,(k,old,new)
  assert [r['p'] for r in aa]==[r['p'] for r in bb],k
  if not k.endswith('-special'):assert not aa and not bb,k
  ticks+=1
 if k.endswith('-special'):
  bp=B/(k+'-impact.webp'); ap=A/bp.name
  assert ImageChops.difference(Image.open(bp),Image.open(ap)).getbbox(),k
  hit=[(f['q'],f['hp'][1]) for f,p in zip(left[1:],left) if f['hp'][1]!=p['hp'][1]]
  special.append({'case':k,'hit':hit,'duelUntil':left[-1]['duelUntil']})
 else:
  controls+=1
assert len(special)==12 and ticks==1872
summary={'before':d0['sha'],'candidate':d1['sha'],'contexts':len(special),'unchangedTicks':ticks,'controlScenariosWithoutM10Overlay':controls,'special':special}
Path('SONUC.json').write_text(json.dumps(summary,indent=2)+'\n')
gallery=Image.new('RGB',(576,440),'#191922'); pen=ImageDraw.Draw(gallery)
for j,(w,t,lane,y) in enumerate(((740,'ally',0,62),(800,'enemy',1,142))):
 key=f'{w}-{t}-{lane}-af37_kizil_duellocu-special-impact.webp'
 for i,d in enumerate((B,A)):
  x=i*288; yy=j*220; im=Image.open(d/key); mid=im.width//2
  im=im.crop((mid-90,y,mid+90,y+116)).resize((278,180),Image.Resampling.LANCZOS)
  gallery.paste(im,(x+5,yy+30))
  pen.text((x+8,yy+11),f'{w} x 360 | '+('ONCE' if i==0 else 'SONRA'),fill='white')
gallery.save('KANIT.webp',quality=90)
print(json.dumps({k:v for k,v in summary.items() if k!='special'}))
