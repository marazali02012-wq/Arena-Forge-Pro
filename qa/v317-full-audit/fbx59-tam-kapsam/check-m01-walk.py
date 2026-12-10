from pathlib import Path
from PIL import Image,ImageDraw
import json,sys,math
a,b,out=map(Path,sys.argv[1:])
x,y=[json.loads((p/'checks.json').read_text()) for p in (a,b)]
assert len(x['runs'])==len(y['runs'])==12 and x['atlas']==y['atlas']
counts=[]
for r,s in zip(x['runs'],y['runs'],strict=True):
 w,t,l=r['width'],r['team'],r['lane'];assert (w,t,l)==(s['width'],s['team'],s['lane'])
 changed=used=0
 for i,(j,k) in enumerate(zip(r['rows'],s['rows'],strict=True)):
  assert {p:v for p,v in j.items() if p not in ('feet','fbx')}=={p:v for p,v in k.items() if p not in ('feet','fbx')}
  assert not j['fbx']
  if not k['fbx']:continue
  assert k['m01']=='af37_kilicli_asker' and j['feet'] and k['feet']
  used+=1
  for (x0,y0),(x1,y1) in zip(j['feet'],k['feet']):
   assert abs(x0-x1)<1e-8 and math.isfinite(y1)
   changed+=abs(y0-y1)>1e-5
 assert used and changed,(w,t,l,used,changed)
 counts.append(dict(width=w,team=t,lane=l,fbx_render_ticks=used,swing_y_changes=changed))
 if (w,t,l) in ((740,'ally',0),(800,'enemy',2)):
  for i in (7,15,23,31):
   f=f'{w}-{t}-lane{l}-{i:03}-flow.webp'
   o,n=[Image.open(p/f).convert('RGB') for p in (a,b)]
   c=Image.new('RGB',(o.width,o.height*2+42),(20,25,32));d=ImageDraw.Draw(c)
   d.text((8,3),'STOK ADIM',fill='white');d.text((8,o.height+24),'FBX ADIM ADAYI',fill='white')
   c.paste(o,(0,21));c.paste(n,(0,o.height+42));c.save(out/f,quality=86)
(out/'counts.json').write_text(json.dumps(counts,indent=2))
print('12/12 FBX swing draws, same game coordinates and feet x; no full M01 acceptance')
