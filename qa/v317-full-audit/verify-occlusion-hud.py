import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
a,b=(json.loads((Path(p)/'RESULTS.json').read_text()) for p in ('hud-old','hud-new'))
assert [x['type'] for x in a]==[x['type'] for x in b]==['front','back']
res={}
for x,y in zip(a,b):
 assert len(x['seq'])==len(y['seq'])==28
 on=[]
 for i,(r,s) in enumerate(zip(x['seq'],y['seq'])):
  assert r['mode']==s['mode']=='2d' and not r['err'] and not s['err']
  for u,v in zip(r['positions'],s['positions']):
   assert all(u[k]==v[k] for k in ('hp','x','lane','kind','custom','hurt','flash'))
   assert abs(u['vis']['px']-v['vis']['px'])<1e-7
  assert not r['positions'][1]['drawnHud']
  if s['positions'][1]['drawnHud']:on.append(i)
  assert not s['positions'][0]['drawnHud']
 if x['type']=='front':assert not on
 else:assert 13 in on and 0 not in on and 27 not in on and len(on)==on[-1]-on[0]+1
 res[x['type']]={'olderShown':[],'candidateShown':on,'size_position_hp_equal':True}
print(json.dumps(res,indent=2))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20)
img=Image.new('RGB',(730,330),'#14212c');d=ImageDraw.Draw(img)
for i,(folder,caption) in enumerate((('hud-old','Önce'),('hud-new','Aday'))):
 m=Image.open(Path(folder)/'2d-back-13.png').crop((269,16,470,176)).resize((360,287))
 img.paste(m,(365*i,32));d.text((365*i+12,4),caption,font=font,fill='white')
img.save('DEV-ARKA-KANIT.webp',quality=82,method=6)
